from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_INPUT = (By.ID, "login_username")
    PASSWORD_INPUT = (By.ID, "login_pwd")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Sign In']")
    PROCEED_BUTTON = (By.XPATH, "//button[normalize-space()='Proceed']")

class HomePageLocators:
    LOGO = (By.XPATH, "//img[@alt='boma yangu logo']")
    # DASHBOARD_HEADER = (By.XPATH, "//h1[contains(text(),'Dashboard')]")  # Update based on actual text

class StartApplication:
    START = (By.XPATH, "//button[normalize-space()='Start']")

class PersonalInformation:
    PASSPORTPHOTO_INPUT = (By.NAME, "passport_photo")
    # Hidden input fields (recommended for automation)
    KRAPIN_INPUT = (By.NAME, "tin_certificate")
    TAXCOMPLIANCE_INPUT = (By.NAME, "kra_tax_compliance_number_copy")
    PWDCERTIFICATE_INPUT = (By.NAME, "ncpwd_certificate")

    # Other fields
    SINGLE = (By.ID, "single")
    MARRIED = (By.ID, "married")
    WIDOWED = (By.ID, "widowed")
    PWD_NO = (By.ID, "no_disabilty")
    PWD_YES = (By.ID, "yes_disabilty")
    PWD_REG_NUMBER = (By.ID, "NCPWD_registration_number")
    MALE_HEADED = (By.ID, "male_headed")
    FEMALE_HEADED = (By.ID, "female_headed")
    NUMBEROFDEPENDANTS = (By.ID, "personal_info_number_of_dependants")

    # save and continue button
    SAVE_AND_CONTINUE = (By.XPATH, "//button[normalize-space()='Save and Continue']")

class AdditionalInfo:
    RECEIVED_DA = (By.ID, "no")
    ALLOCATED_HSE = (By.ID, "previously_allocated_house_no")
    CHANGE_UNIT = (By.ID, "change_unit_no")

class ApplicantContactInfo:
    COUNTRY = (By.ID, "kenyan")
    COUNTY_DROPDOWN = (By.XPATH, "//span[@id='county-selected_value-placeholder']")
    COUNTY = (By.XPATH, "//li[@role='option' and text()='Busia']")
    SUB_COUNTY_DROPDOWN = (By.XPATH, "//select[@id='county']")
    SUB_COUNTY = (By.XPATH, "//select[@id='county']/option[text()='Butula']")
    CITY = (By.ID, "city_or_town")
    DIVISION = (By.ID, "division")
    LOCATION = (By.ID, "location")
    SUB_LOCATION = (By.ID, "sub_location")
    SAVE_AND_CONTINUE = (By.XPATH, "//button[normalize-space()='Save and Continue']")

class EmploymentAndIncome:
    EMPLOYED = (By.ID, "employed")
    UNEMPLOYED = (By.ID, "unemployed")
    FORMALORINFORMAL = (By.ID, "formal")
    PROFESSION_DROPDOWN = (By.ID, "profession-selected_value")
    GROSS_MONTHLY_INCOME = (By.ID, "monthly_income") 
    TAX_RETURN = (By.NAME, "latest_tax_return")
    MORTGAGE_LOAN = (By.ID, "no_mortgage_or_loan")

class HousingSituation:
    RENT = (By.ID, "rent")
    CURRENT_RESIDENCE = (By.ID, "physical_address")
    COUNTY_DROPDOWN = (By.XPATH, "//span[@id='county-selected_value-placeholder']")
    COUNTY = (By.XPATH, "//li[@role='option' and text()='Busia']")
    PAY_RENT = (By.ID, "rent-pay")
    CURRENT_RENT = (By.ID, "current_mortgage_or_monthly_payment")
    DURATION_RESIDENCE = (By.ID, "duration_in_residence")

class HousingPreference:
    LIVING_WITH_PWD_NO = (By.ID, "with_pwd")

class ModeOfPayment:
    CASH = (By.ID, "cash")
    CASH_SAVED = (By.ID, "cash_saved")
    BANK_GUARANTEE= (By.ID, "bank_guarantee")
    BANK_UPLOAD = (By.NAME, "bank_guarantee")

class Preview:
    SAVE_AND_CONTINUE = (By.XPATH, "//button[normalize-space()='Save and Continue']")

class ApplicationDeclaration:
    TERMS_CONDITIONS = (By.ID, "grant-board-permission")
    CONSENT_VERIFICATION = (By.ID, "declare-correct-info")
    READ_UNDERSTOOD = (By.ID, "declare-true-info")
    FINISH_BTN = (By.XPATH, "//button[normalize-space()='Finish']")

class Agency:
    AGENCY_BTN = (By.ID, "an-agency")
    REFERRAL_CODE = (By.ID, "agent-search")
    SEARCH = (By.XPATH, "//button[normalize-space()='Search']")
    PROCEED = (By.XPATH, "//button[@type='submit' and contains(@class,'btn-primary') and normalize-space(text())='Proceed']")
    PROCEED2 = (By.XPATH, "//button[contains(@class,'btn-primary') and text()=' Proceed ']")
    ALLOCATION_UPLOAD = (By.NAME, "application_form")






