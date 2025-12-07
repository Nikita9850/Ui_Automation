*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}         https://www.myntra.com/
${BROWSER}     chrome

*** Test Cases ***
Myntra Login Test
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Sleep    10s
    Close Browser
