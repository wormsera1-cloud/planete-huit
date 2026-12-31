create table if not exists jeu.salons (
  code text primary key check (code ~ '^[A-Z]{4}$'),
  manche int not null default 0,
  partie jsonb,
  debut timestamptz,
  vu timestamptz not null default now()
);
create table if not exists jeu.salon_joueurs (
  code text not null references jeu.salons(code) on delete cascade,
  tel text not null check (tel ~ '^[a-z0-9]{12}$'),
  num int not null,
  pseudo text not null check (char_length(pseudo) between 1 and 14),
  ver text not null check (char_length(ver) <= 20),
  vu timestamptz not null default now(),
  primary key (code, tel), unique (code, num)
);
create table if not exists jeu.salon_scores (
  code text not null,
  tel text not null,
  manche int not null,
  fait int not null check (fait between 0 and 20),
  points int not null check (points between 0 and 1000),
  fini boolean not null,
  detail jsonb check (octet_length(detail::text) <= 1000),
  primary key (code, tel, manche),
  foreign key (code, tel) references jeu.salon_joueurs(code, tel) on delete cascade
);
alter table jeu.salons enable row level security;
alter table jeu.salon_joueurs enable row level security;
alter table jeu.salon_scores enable row level security;

create or replace function public.salon_entrer(c text, t text, n text, v text) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
declare k int;
begin
  perform 1 from jeu.salons where code = c for update;
  if not found then return false; end if;
  update jeu.salon_joueurs set pseudo = n, ver = v, vu = now() where code = c and tel = t;
  if found then return true; end if;
  select coalesce(max(num), 0) + 1 into k from jeu.salon_joueurs where code = c;
  if k > 20 then raise exception 'salon plein' using errcode = '22023'; end if;
  insert into jeu.salon_joueurs(code, tel, num, pseudo, ver) values (c, t, k, n, v);
  return true;
end $$;

create or replace function public.salon_creer(c text, t text, n text, v text) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
begin
  delete from jeu.salons where vu < now() - interval '2 days';
  if (select count(*) from jeu.salons) >= 5000 then
    raise exception 'trop de salons' using errcode = '22023';
  end if;
  insert into jeu.salons(code) values (c);
  return public.salon_entrer(c, t, n, v);
end $$;

create or replace function public.salon_lancer(c text, t text, m int, p jsonb) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
begin
  if octet_length(p::text) > 1000 then
    raise exception 'partie refusee' using errcode = '22023';
  end if;
  update jeu.salons set manche = m, partie = p, debut = now() + interval '6 seconds', vu = now()
  where code = c and manche = m - 1 and m <= 500
    and exists (select 1 from jeu.salon_joueurs j where j.code = c and j.tel = t);
  return found;
end $$;

create or replace function public.salon_score(c text, t text, m int, k int, s int, f boolean, d jsonb) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
begin
  if not exists (select 1 from jeu.salons x where x.code = c and m between greatest(1, x.manche - 1) and x.manche) then
    return false;
  end if;
  insert into jeu.salon_scores as a (code, tel, manche, fait, points, fini, detail)
  values (c, t, m, k, s, f, d)
  on conflict (code, tel, manche) do update
    set fait = excluded.fait, points = excluded.points, fini = excluded.fini, detail = excluded.detail
    where not a.fini and excluded.fait >= a.fait;
  return found;
end $$;

create or replace function public.salon_etat(c text, t text) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare r jsonb;
begin
  update jeu.salon_joueurs set vu = now() where code = c and tel = t;
  if not found then return null; end if;
  select jsonb_build_object('m', x.manche, 'p', x.partie, 'dans', extract(epoch from x.debut - now()),
    'j', (select jsonb_agg(jsonb_build_object('i', j.num, 'n', j.pseudo, 'v', j.ver, 'moi', j.tel = t,
        'ici', j.vu > now() - interval '20 seconds',
        'tot', (select coalesce(sum(a.points), 0) from jeu.salon_scores a where a.code = c and a.tel = j.tel and a.fini)) order by j.num)
      from jeu.salon_joueurs j where j.code = c),
    'r', (select coalesce(jsonb_agg(jsonb_build_object('i', j.num, 'k', a.fait, 's', a.points, 'f', a.fini, 'd', a.detail)), '[]'::jsonb)
      from jeu.salon_scores a join jeu.salon_joueurs j on j.code = a.code and j.tel = a.tel
      where a.code = c and a.manche = x.manche))
  into r from jeu.salons x where x.code = c;
  return r;
end $$;

revoke all on function public.salon_entrer(text, text, text, text), public.salon_creer(text, text, text, text),
  public.salon_lancer(text, text, int, jsonb), public.salon_score(text, text, int, int, int, boolean, jsonb),
  public.salon_etat(text, text) from public;
grant execute on function public.salon_entrer(text, text, text, text), public.salon_creer(text, text, text, text),
  public.salon_lancer(text, text, int, jsonb), public.salon_score(text, text, int, int, int, boolean, jsonb),
  public.salon_etat(text, text) to anon;

notify pgrst, 'reload schema';
select 'Mode challenge pret' as resultat;
