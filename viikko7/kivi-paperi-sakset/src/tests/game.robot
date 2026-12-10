*** Settings ***
Resource         resource.robot
Suite Setup      Start Browser
Suite Teardown   Close Browser
Test Setup       Open Game
Test Teardown    Close Page

*** Test Cases ***
Play Against AI And See Round Result
    Click    button[aria-label="Kivi"]
    Get Text    id=player-hand    *=    Kivi
    Get Text    id=opponent-hand    *=    Paperi
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    1
    Get Text    id=message    ==    Tällä kertaa vastustaja vei kierroksen.

Play Two Player Round
    Select Options By    id=mode    value    players
    Get Text    id=opponent-label    ==    PELAAJA 2
    Click    button[aria-label="Kivi"]
    Get Text    id=prompt    ==    Pelaaja 2, valitse siirto
    Click    button[aria-label="Sakset"]
    Get Text    id=player-hand    *=    Kivi
    Get Text    id=opponent-hand    *=    Sakset
    Get Text    id=player-score    ==    1
    Get Text    id=opponent-score    ==    0

Switch To Advanced AI
    Select Options By    id=mode    value    advanced
    Click    button[aria-label="Paperi"]
    Get Text    id=opponent-hand    *=    Kivi
    Get Text    id=player-score    ==    1
    Get Text    id=opponent-score    ==    0
    Get Text    id=message    ==    Kierros sinun!

Reset Score For New Game
    Click    button[aria-label="Kivi"]
    Click    id=reset
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    0
    Get Text    id=tie-score    ==    0
    Get Text    id=player-hand    ==    —

*** Keywords ***
Start Browser
    New Browser    chromium    headless=True
    New Context
