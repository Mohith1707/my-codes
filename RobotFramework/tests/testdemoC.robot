*** Settings ***
Documentation    To validate the login form
Library    SeleniumLibrary
Library    String
Library    Collections
Test Setup    open the browser with the Mortgage Payment URL
Test Teardown    Close Browser
Resource    resource.robot

*** Variables ***
${Error_Message_Login}        css:.alert-danger

*** Test Cases ***
Validation of Child Window Functionality
    Select the link of the Child Window
    Verify whether the user is switched to child window
    Capture the mail id appeared in the child window
    Switch to Parent window and enter the captured mail id

*** Keywords ***
Select the link of the Child Window
    Click Element    xpath://a[@href='https://rahulshettyacademy.com/documents-request']
    Sleep    5

Verify whether the user is switched to child window
    Switch Window    NEW
    Element Text Should Be    css:h1    DOCUMENTS REQUEST

Capture the mail id appeared in the child window
    ${title} =    Get Text    css:.red
    @{words} =    Split String    ${title}    at
    ${split_text} =    Get From List    ${words}    1
    ${words2} =    Split String    ${split_text}
    ${email} =    Get From List    ${words2}    0
    Set Global Variable    ${email}

Switch to Parent window and enter the captured mail id
    Switch Window    MAIN
    Title Should Be    LoginPage Practise | Rahul Shetty Academy
    Input Text    id:username    ${email}
