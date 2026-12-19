*** Settings ***
Library    Browser

*** Variables ***
${BASE_URL}    http://127.0.0.1:8000

*** Keywords ***
Open Game
    New Page    ${BASE_URL}
    Get Title    ==    Kivi · paperi · sakset
    Get Text    id=prompt    ==    Valitse kätesi
