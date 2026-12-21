# Quizzer
## Prosty program umożliwiający tworzenie quizów za pomocą prostych baz danych.

### Akceptowane typy plików:
- .json
- .yaml / .yml

### Wymagane jest PyYAML
```
pip install pyyaml
```


## Wzór bazy danych dla .json:
```
{
    "name": "Nazwa bazy danych",
    "questions": [
        {
            "cnt": "Przykładowe pytanie",
            "ans": [
                [
                    "Odpowiedź nieprawidłowa",
                    false
                ],
                [
                    "Odpowiedź prawidłowa",
                    true
                ]
            ]
        }
    ]
}
```
### Możesz dodać więcej pytań.
### Wszystkie bazy umieść w folderze ```database```.
### Program ma wgrane dwie przykładowe bazy danych.