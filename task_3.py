world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
    2022: 'Аргентина'
}

def print_champions():
    for k, v in world_champions.items():
        print(f'{k} - {v}')

def champion_check(country, world_champions):
    if country in world_champions.values():
        print(f'{country} cтановилась чемпионом мира по футболу в 21 веке!')
    else:
        print(f'{country} не выигрывала чемпионат мира по футболу в 21 веке.')


country = 'Италия'
print_champions()
champion_check(country, world_champions)
