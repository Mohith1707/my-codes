*** Settings ***
Documentation    To validate the login form
Library    SeleniumLibrary
Test Teardown    Close Browser
Test Template    Validate Unsuccessful Login    

*** Variables ***
${Error_Message_Login}        css:.alert-danger

*** Test Cases ***    username               password
Invalid Username       yello                 learning
Invalid Password       rahulshettyacademy    6545411  
Special Characters     ??????                478741451



*** Keywords ***
Validate Unsuccessful Login
    [Arguments]        ${username}        ${password}
    open the browser with the Mortgage Payment URL
    Fill the login form    ${username}    ${password}
    Wait until it checks and displays error message
    Verify error message is correct
    
    
open the browser with the Mortgage Payment URL
    Create Webdriver    Chrome
    Go To    https://rahulshettyacademy.com/loginpagePractise/

Fill the login form
    [Arguments]       ${username}    ${password}
    Input Text        id:username    ${username}
    Input Password    id:password    ${password}
    Click Button      id:signInBtn

Wait until it checks and displays error message
    Wait Until Element Is Visible    ${Error_Message_Login}

Verify error message is correct
    #${result}=    Get Text    ${Error_Message_Login}
    #Should Be Equal As Strings    ${result}    Incorrect username/password.
    Element Text Should Be    ${Error_Message_Login}    Incorrect username/password.