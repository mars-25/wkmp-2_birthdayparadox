# Paradox dnia urodzin
import datetime, random

def getBirthdays(numberOfBirthdays):
    """Zwraca listę losowych dni urodzin."""
    birthdays = []
    for i in range(numberOfBirthdays):
        # Rok nie jest ważny dla symulacji, o ile dni urodzin 
        # wypadają w tym samym roku (używamy roku nieprzestępnego).
        startOfYear = datetime.date(2001, 1, 1)

        # Wylosuj dzień w roku: 
        randomNumberOfDays = datetime.timedelta(random.randint(0, 364))
        birthday = startOfYear + randomNumberOfDays
        birthdays.append(birthday)
    return birthdays

def getMatch(birthdays):
    """Zwraca datę urodzin, która pojawia się więcej niż raz 
    w liście urodzin, lub None, jeśli nie ma powtórzeń."""
    if len(birthdays) == len(set(birthdays)):
        return None # Wszystkie dni są unikatowe.
    
    # Porównaj każde urodziny z pozostałymi.
    # Wartość 'set(birthdays)' jest szybszą metodą sprawdzania duplikatów 
    # (zamiast pętli, którą można zastosować, gdyby 'set' był niedostępny).
    for a, birthdayA in enumerate(birthdays):
        # Sprawdzanie 'birthdays[a + 1:]' zapobiega podwójnemu porównywaniu 
        # i porównywaniu elementu z samym sobą.
        for birthdayB in birthdays[a + 1:]:
            if birthdayA == birthdayB:
                return birthdayA # Zwróć pasujące urodziny.
    return None # Na wypadek, gdyby set() nie działał, a kod przeszedł pętle (choć mało prawdopodobne).

# Wyświetl wstęp.
print('''Paradoks Dnia Urodzin. 
      Paradoks Dnia Urodzin pokazuje, że w grupie N osób prawdopodobieństwo,
      że dwie osoby mają urodziny w tym samym dniu, jest zaskakująco duże.
      Ten program wykorzystuje metodę Monte Carlo (czyli powtarzalne losowe 
      symulacje), aby oszacować to prawdopodobieństwo. 
      
      (To tak naprawdę nie jest paradoks, a jedynie zaskakujący wynik.)
      ''')

# Deklaracja krotki z miesiącami.
MONTHS = ('Sty', 'Lut', 'Mar', 'Kwi', 'Maj', 'Cze', 'Lip', 'Sie', 'Wrz', 
          'Paź', 'Lis', 'Gru')

while True: # Pytaj, dopóki użytkownik nie poda odpowiedniej wartości.
    print('Ile dni urodzin powinienem wygenerować? (Maks. 100)')
    response = input('>')
    if response.isdecimal() and (0 < int(response) <= 100):
        numBDays = int(response)
        break # Użytkownik podał odpowiednią wartość.
print()

# Wygeneruj i wyświetl dni urodzin. 
print('Oto', numBDays, 'wylosowanych dni urodzin:')
birthdays = getBirthdays(numBDays)

# Formatowanie wyświetlania listy urodzin
for i, birthday in enumerate(birthdays):
    monthName = MONTHS[birthday.month - 1]
    dateText = '{} {}'.format(monthName, birthday.day)
    
    if i != 0:
        # Po pierwszym dniu urodzin wyświetl przecinek i spację.
        print(', ', end='')
        
    print(dateText, end='')
print()
print()

# Sprawdź, czy są takie same dni urodzin. 
match = getMatch(birthdays)

# Wyświetl wyniki.
print('W tej symulacji... ', end='')
if match != None:
    monthName = MONTHS[match.month - 1]
    dateText = '{} {}'.format(monthName, match.day)
    print('kilka osób ma urodziny:', dateText)
else:
    print('nie ma takich samych dni urodzin.')
print()

# Przeprowadzenie 100 000 symulacji.
print('Generuję', numBDays, 'losowych dni urodzin 100 000 razy...')
input('Naciśnij Enter, aby rozpocząć symulację...')

print('Przeprowadzam kolejnych 100 000 symulacji...')
simMatch = 0 # Liczba symulacji, w których wystąpiły te same dni urodzin.

for i in range(100_000):
    # Wyświetlenie postępu co 10 000 symulacji.
    if i % 10_000 == 0:
        print(i, 'przeprowadzonych symulacji...')
        
    birthdays = getBirthdays(numBDays)
    if getMatch(birthdays) != None:
        simMatch = simMatch + 1
        
print('100 000 przeprowadzonych symulacji.')

# Wyświetlanie wyników symulacji.
probality = round(simMatch / 100_000 * 100, 2)

print('--- Wyniki Symulacji ---')
print('Ze 100 000 symulacji dla', numBDays, 'osób, ten sam')
print('dzień urodzin wystąpił', simMatch, 'razy. Oznacza to,')
print('że dla', numBDays, 'ludzi istnieje', probality, '% szans, iż')
print('dwie lub więcej osób będzie miało urodziny w tym samym dniu.')
print('To prawdopodobnie więcej, niż przypuszczałeś!')