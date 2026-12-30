create schema if not exists jeu;
revoke all on schema jeu from public;

create table if not exists jeu.equipes (
  code text primary key check (code ~ '^[A-Z0-9]{6}$'),
  nom text not null check (char_length(nom) between 1 and 20),
  cree timestamptz not null default now()
);
create table if not exists jeu.scores (
  code text not null references jeu.equipes(code),
  jour int not null,
  tel text not null check (tel ~ '^[a-z0-9]{12}$'),
  pseudo text not null check (char_length(pseudo) between 1 and 14),
  points int not null check (points between 0 and 1000),
  jeu text not null check (char_length(jeu) <= 12),
  envoye timestamptz not null default now(),
  primary key (code, jour, tel)
);
alter table jeu.equipes enable row level security;
alter table jeu.scores enable row level security;

create or replace function public.equipe_creer(c text, n text) returns text
language sql volatile security definer set search_path = '' as $$
  insert into jeu.equipes(code, nom) values (c, n) returning nom;
$$;

create or replace function public.equipe_nom(c text) returns text
language sql stable security definer set search_path = '' as $$
  select nom from jeu.equipes where code = c;
$$;

create or replace function public.score_envoyer(c text, d int, t text, n text, p int, j text) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
declare k int;
begin
  if to_date(d::text, 'YYYYMMDD') not between current_date - 9 and current_date + 1 then
    raise exception 'jour refuse' using errcode = '22023';
  end if;
  select count(*) into k from jeu.scores s where s.code = c and s.jour = d;
  if k >= 200 then
    raise exception 'equipe pleine' using errcode = '22023';
  end if;
  insert into jeu.scores(code, jour, tel, pseudo, points, jeu)
  values (c, d, t, n, p, j) on conflict do nothing;
  return found;
end $$;

create or replace function public.equipe_scores(c text, d int) returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(x.jour, x.l), '{}'::jsonb) from (
    select s.jour, jsonb_object_agg(s.tel, jsonb_build_object('n', s.pseudo, 'p', s.points, 'j', s.jeu)) l
    from jeu.scores s where s.code = c and s.jour >= d group by s.jour) x;
$$;

revoke all on function public.equipe_creer(text, text), public.equipe_nom(text),
  public.score_envoyer(text, int, text, text, int, text), public.equipe_scores(text, int) from public;
grant execute on function public.equipe_creer(text, text), public.equipe_nom(text),
  public.score_envoyer(text, int, text, text, int, text), public.equipe_scores(text, int) to anon;

notify pgrst, 'reload schema';
select 'Classement pret' as resultat;
