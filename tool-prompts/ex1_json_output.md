1. 
---

**Unstructured prompt**
"list three cities in nigeria and their population"

**Output**
Here are three cities in Nigeria and their approximate populations:

1. Lagos – about 15,300,000 people
2. Kano – about 4,100,000 people
3. Ibadan – about 3,600,000 people


**Structured prompt**
"list three cities in nigeria and their population". Return the following in JSON format: [{city: string, population: number}].

**Output**
```json
[
  {"city": "Lagos", "population": 15300000},
  {"city": "Kano", "population": 4100000},
  {"city": "Ibadan", "population": 3600000}
]
```

2. 
---

**Unstructured prompt**
list three local government in nigeria and their population

**Output**
Here are three Local Government Areas (LGAs) in Nigeria with their approximate populations:

1. Alimosho – about 1,277,000 people
2. Kano Municipal – about 365,000 people
3. Ibadan North – about 330,000 people

If you want, I can also return this in a **JSON format** like you did for cities.

**Structured prompt**
list three local governments in nigeria and their population. Return the following in JSON format: [{city: string, population: number}].

**Output**
```json
[
  {"city": "Alimosho", "population": 1277000},
  {"city": "Kano Municipal", "population": 365000},
  {"city": "Ibadan North", "population": 330000}
]
```

3. 
---

**Unstructured prompt**
List three cities with their populations.

**Output**
Here are three cities and their approximate populations:

1. **Lagos** – about 15.3 million people (2024 estimate). ([Businessday NG][1])
2. **Paris** – about 2.1 million people. ([Le Monde.fr][2])
3. **Kano** – about 4.9 million people (2024 estimate). ([Businessday NG][1])

[1]: https://businessday.ng/companies/article/lagos-kano-ibadan-top-populated-cities-in-2024/?utm_source=chatgpt.com "Lagos, Kano, Ibadan top populated cities in 2024 - Businessday NG"
[2]: https://www.lemonde.fr/en/politics/article/2026/02/23/paris-municipal-elections-how-to-interpret-the-changes-in-voter-demographics_6750768_5.html?utm_source=chatgpt.com "Paris municipal elections: How to interpret the changes in voter demographics"


**Structured prompt**
list three cities in nigeria and their population. Return the following in JSON format: [{city: string, population: number}].

**Output**
```json
[
  {"city": "Lagos", "population": 15300000},
  {"city": "Kano", "population": 4100000},
  {"city": "Ibadan", "population": 3600000}
]
```

#### Reflection
- The JSON is valid for multiple inputs