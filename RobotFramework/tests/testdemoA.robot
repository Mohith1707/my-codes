*** Settings ***
Documentation    To validate the login form
Library    SeleniumLibrary
Test Teardown    Close Browser

*** Variables ***
${Error_Message_Login}        css:.alert-danger

*** Test Cases ***
Validate Unsuccessful Login
    open the browser with the Mortgage Payment URL
    Fill the login form
    Wait until it checks and displays error message
    Verify error message is correct

*** Keywords ***
open the browser with the Mortgage Payment URL
    Create Webdriver    Chrome
    Go To    https://rahulshettyacademy.com/loginpagePractise/

Fill the login form
    Input Text        id:username    mohithsarabu
    Input Password    id:password    123456789
    Click Button      id:signInBtn

Wait until it checks and displays error message
    Wait Until Element Is Visible    ${Error_Message_Login}

Verify error message is correct
    #${result}=    Get Text    ${Error_Message_Login}
    #Should Be Equal As Strings    ${result}    Incorrect username/password.
    Element Text Should Be    ${Error_Message_Login}    Incorrect username/password.
