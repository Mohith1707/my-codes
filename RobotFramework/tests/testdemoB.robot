*** Settings ***
Documentation    To validate the login form
Library    SeleniumLibrary
Library    Collections
Test Setup    open the browser with the Mortgage Payment URL
Test Teardown    Close Browser Session
Resource    resource.robot

*** Variables ***
${Error_Message_Login}        css:.alert-danger
${Shop_page_load}             css:.nav-link

*** Test Cases ***
#Validate Unsuccessful Login
    
#    Fill the login form    ${user_name}    ${invalid_password}
#    Wait until the element is located in the page    ${Error_Message_Login}
#    Verify error message is correct

Validate Cards Display in the Shopping Page
    Fill The Login Form    ${user_name}    ${valid_password}
    Wait until the element is located in the page    ${Shop_page_load}
    Verify Card Titles in the Shop Page
    Select the Card    Blackberry

Select the Form and navigate to Child Window
    Fill the Login Details and Select the User option


*** Keywords ***

Fill the login form
    [Arguments]    ${username}    ${password}
    Input Text        id:username    ${username}
    Input Password    id:password    ${password}
    Click Button      id:signInBtn

Wait until the element is located in the page
    [Arguments]    ${element}
    Wait Until Element Is Visible    ${element}

Verify error message is correct
    #${result}=    Get Text    ${Error_Message_Login}
    #Should Be Equal As Strings    ${result}    Incorrect username/password.
    Element Text Should Be    ${Error_Message_Login}    Incorrect username/password.

Verify Card Titles in the Shop Page
    @{expected_list} =    Create List    iphone X    Samsung Note 8    Nokia Edge    Blackberry
    ${elements} =    Get Webelements    css:.card-title
    @{actual_list} =    Create List    
    FOR    ${element}    IN    @{elements}
        Log    ${element.text}
        Append To List    ${actual_list}    ${element.text}
    END
    Lists Should Be Equal    ${actual_list}    ${expected_list}

Select the Card
    [Arguments]    ${cardName}
    ${elements} =    Get Webelements    css:.card-title
    ${index} =    Set Variable    1
    FOR    ${element}    IN    @{elements}
        Exit For Loop If    '${cardName}' == '${element.text}'
        ${index} =    Evaluate    ${index} + 1
    END
    Click Button    xpath:(//div[@class='card-footer'])[${index}]/button

Fill the Login Details and Select the User option
    Input Text        id:username    ${user_name}
    Input Password    id:password    ${valid_password}
    Click Element     css:input[value='user']
    Wait Until Element Is Visible    css:.modal-content
    Click Element     okayBtn
    Select From List By Value    css:select.form-control    teach
    Select Checkbox    id:terms
    Checkbox Should Be Selected    id:terms
