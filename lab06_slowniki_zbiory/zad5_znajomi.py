# Lab 06 – Zadanie 5 (☆, dodatkowe): Wspólni znajomi
#
# Dwie linie: znajomi pierwszej i drugiej osoby (imiona oddzielone spacjami).
# Wypisz posortowane alfabetycznie, imiona po przecinku:
#     Wspólni: Ewa, Jan                        <- część wspólna (intersection, &)
#     Wszyscy: Ala, Ewa, Jan, Ola, Piotr       <- suma (union, |)
#     Tylko pierwszej osoby: Ala, Ola          <- różnica (difference, -)
#     Tylko jednej z osób: Ala, Ola, Piotr     <- różnica symetryczna (^)

# TODO: Twój kod poniżej
group1 = set(input().split())
group2 = set(input().split())

common = sorted(group1 & group2)
all_people = sorted(group1 | group2)
only_first = sorted(group1 - group2)
only_one = sorted(group1 ^ group2)

print(f"Wspólni: {', '.join(common)}")
print(f"Wszyscy: {', '.join(all_people)}")
print(f"Tylko pierwszej osoby: {', '.join(only_first)}")
print(f"Tylko jednej z osób: {', '.join(only_one)}")
