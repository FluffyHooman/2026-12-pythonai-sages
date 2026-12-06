import pandas as pd
from pathlib import Path


pd.set_option('display.width', 200)
pd.set_option('display.max_columns', 15)
pd.set_option('display.max_rows', 100)
pd.set_option('display.min_rows', 100)
pd.set_option('display.max_seq_items', 100)


GDP = 'https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)'
POPULATION = 'https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population'
RESULT = Path(__file__).parent / 'result.csv'
USD = 1

COUNTRIES = {
    'Abkhazia': 'Abkhazia',
    'American Samoa (US)': 'American Samoa',
    'Anguilla (UK)': 'Anguilla',
    'Anguilla': 'Anguilla',
    'Aruba (Netherlands)': 'Aruba',
    'Aruba': 'Aruba',
    'Bermuda (UK)': 'Bermuda',
    'Bermuda': 'Bermuda',
    'British Virgin Islands (UK)': 'British Virgin Islands',
    'British Virgin Islands': 'British Virgin Islands',
    'Cayman Islands (UK)': 'Cayman Islands',
    'Cayman Islands': 'Cayman Islands',
    'Christmas Island (Australia)': 'Christmas Island',
    'Cocos (Keeling) Islands (Australia)': 'Cocos Islands',
    'Congo': 'Congo',
    'Cook Islands (New Zealand)': 'Cook Islands',
    'Cook Islands': 'Cook Islands',
    'Curaçao (Netherlands)': 'Curaçao',
    'Curaçao': 'Curaçao',
    'DR Congo': 'DR Congo',
    'Democratic Republic of the Congo': 'DR Congo',
    'Falkland Islands (UK)': 'Falkland Islands',
    'Faroe Islands (Denmark)': 'Faroe Islands',
    'Federated States of Micronesia': 'Micronesia',
    'French Polynesia (France)': 'French Polynesia',
    'French Polynesia': 'French Polynesia',
    'Gibraltar (UK)': 'Gibraltar',
    'Greenland (Denmark)': 'Greenland',
    'Greenland': 'Greenland',
    'Guam (US)': 'Guam',
    'Guernsey (UK)': 'Guernsey',
    'Hong Kong (China)': 'Hong Kong',
    'Hong Kong': 'Hong Kong',
    'Isle of Man (UK)': 'Isle of Man',
    'Jersey (UK)': 'Jersey',
    'Macau (China)': 'Macau',
    'Macau': 'Macau',
    'Micronesia': 'Micronesia',
    'Montserrat (UK)': 'Montserrat',
    'Montserrat': 'Montserrat',
    'New Caledonia (France)': 'New Caledonia',
    'New Caledonia': 'New Caledonia',
    'Niue (New Zealand)': 'Niue',
    'Norfolk Island (Australia)': 'Norfolk Island',
    'Northern Cyprus': 'Northern Cyprus',
    'Northern Mariana Islands (US)': 'Northern Mariana Islands',
    'Pitcairn Islands (UK)': 'Pitcairn Islands',
    'Puerto Rico (US)': 'Puerto Rico',
    'Puerto Rico': 'Puerto Rico',
    'Republic of the Congo': 'Congo',
    'Saint Barthélemy (France)': 'Saint Barthelemy',
    'Saint Helena, Ascension and Tristan da Cunha (UK)': 'Saint Helena',
    'Saint Martin (France)': 'Saint Martin',
    'Saint Pierre and Miquelon (France)': 'Saint Pierre and Miquelon',
    'Sint Maarten (Netherlands)': 'Sint Maarten',
    'Sint Maarten': 'Sint Maarten',
    'South Ossetia': 'South Ossetia',
    'Taiwan': 'Taiwan',
    'Tokelau (New Zealand)': 'Tokelau',
    'Transnistria': 'Transnistria',
    'Turks and Caicos Islands (UK)': 'Turks and Caicos Islands',
    'Turks and Caicos Islands': 'Turks and Caicos Islands',
    'U.S. Virgin Islands (US)': 'U.S. Virgin Islands',
    'Vatican City': 'Vatican',
    'Wallis and Futuna (France)': 'Wallis and Futuna',
    'Western Sahara (disputed)': 'Western Sahara',
    'Zanzibar': 'Zanzibar',
}


gdp = (
    pd
    .read_html(GDP, storage_options={'User-Agent':'myapp'})[2]
    .rename(columns={'Country/Territory': 'country', 'United Nations (2024)[7]': 'gdp'})
    .loc[:, ['country', 'gdp']]
    .replace({'gdp': {'—N/a': None}, 'country': {r'\[.*\]': ''}}, regex=True)
    .dropna()
    .astype({'gdp': 'int64'})
    .sort_values('gdp', ascending=False)
    .replace({'country': COUNTRIES})
    .set_index('country')
    .multiply(1_000_000*USD)
)

population = (
    pd
    .read_html(POPULATION, storage_options={'User-Agent':'myapp'})[0]
    .rename(columns={'Location': 'country', 'Population': 'population'})
    .loc[:, ['country', 'population']]
    .dropna()
    .astype({'population': 'int64'})
    .sort_values('population', ascending=False)
    .replace({'country': COUNTRIES})
    .set_index('country')
)

result = (
    pd
    .merge(gdp, population, left_index=True, right_index=True)
    .assign(percapita=lambda x: x['gdp'] / x['population'])
    .round({'percapita': 2})
    .sort_values('percapita', ascending=False)
).to_csv(RESULT)
