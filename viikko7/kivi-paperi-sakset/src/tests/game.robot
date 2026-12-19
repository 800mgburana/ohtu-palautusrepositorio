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

Game Continues Until Player One Has Three Wins And A Two-Point Lead
    Select Options By    id=mode    value    players
    Play Round Won By    player
    Play Round Won By    opponent
    Play Round Won By    player
    Play Round Won By    opponent
    Play Round Won By    player
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    2
    Get Text    id=prompt    ==    Seuraava kierros?
    Play Round Won By    opponent
    Play Round Won By    player
    Play Round Won By    player
    Get Text    id=player-score    ==    5
    Get Text    id=opponent-score    ==    3
    Get Text    id=message    ==    Voitit koko pelin!
    Get Text    id=prompt    ==    Peli päättyi
    Get Element States    button[aria-label="Kivi"]    contains    disabled

Game Ends As Soon As Player One Has A Three-Win Two-Point Lead
    Select Options By    id=mode    value    players
    Play Round Won By    player
    Play Round Won By    player
    Play Round Won By    player
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    0
    Get Text    id=message    ==    Voitit koko pelin!
    Get Text    id=prompt    ==    Peli päättyi
    Get Element States    button[aria-label="Kivi"]    contains    disabled

Game Can Also Be Won By Player Two
    Select Options By    id=mode    value    players
    Play Round Won By    opponent
    Play Round Won By    player
    Play Round Won By    opponent
    Play Round Won By    player
    Play Round Won By    opponent
    Get Text    id=player-score    ==    2
    Get Text    id=opponent-score    ==    3
    Get Text    id=prompt    ==    Seuraava kierros?
    Play Round Won By    player
    Play Round Won By    opponent
    Play Round Won By    opponent
    Get Text    id=player-score    ==    3
    Get Text    id=opponent-score    ==    5
    Get Text    id=message    ==    Vastustaja voitti koko pelin.
    Get Text    id=prompt    ==    Peli päättyi
    Get Element States    button[aria-label="Kivi"]    contains    disabled

Game Ends As Soon As Player Two Has A Three-Win Two-Point Lead
    Select Options By    id=mode    value    players
    Play Round Won By    opponent
    Play Round Won By    opponent
    Play Round Won By    opponent
    Get Text    id=player-score    ==    0
    Get Text    id=opponent-score    ==    3
    Get Text    id=message    ==    Vastustaja voitti koko pelin.
    Get Text    id=prompt    ==    Peli päättyi
    Get Element States    button[aria-label="Kivi"]    contains    disabled

*** Keywords ***
Start Browser
    New Browser    chromium    headless=True
    New Context

Play Round Won By
    [Arguments]    ${winner}
    IF    '${winner}' == 'player'
        Click    button[aria-label="Kivi"]
        Click    button[aria-label="Sakset"]
    ELSE
        Click    button[aria-label="Sakset"]
        Click    button[aria-label="Kivi"]
    END
