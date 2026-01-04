*** Settings ***

Documentation        A resource file with reusable Keywords and Variables
Library        SeleniumLibrary

*** Variables ***

${user_name}            rahulshettyacademy
${invalid_password}     123456789
${valid_password}       learning
${url}                  https://rahulshettyacademy.com/loginpagePractise/

*** Keywords ***

open the browser with the Mortgage Payment URL
    Create Webdriver    Chrome
    Go To    ${url}

Close Browser Session
   Close Browser