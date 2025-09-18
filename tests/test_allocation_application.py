import pytest
from pages.login_page import LoginPage
from conftest import BASE_URL, EMAIL, PASSWORD
from utils.test_files import PASSPORT_PHOTO,KRA_PIN,TAX_COMPLIANCE,PWD_CERTIFICATE,TAX_RETURN,BANK_UPLOAD,ALLOCATION_UPLOAD
from pages.allocation_application_page import UploadDocumentsPage, StartApplyingPage, AddAdditionalInfo, ApplicantContactInformation,EmploymentStatus,CurrentHousingSituation,BomaHousingPreference,PreviewApplication,DeclarationOfApplication,PrerredModeOfPayment,AgencyThatAssisted

@pytest.fixture
def test_fill_personal_information(setup):
    driver = setup

    # Step 1: Login
    login_page = LoginPage(driver)
    login_page.login(EMAIL, PASSWORD)

    # Step 2: Start application
    start_house_application = StartApplyingPage(driver)
    start_house_application.click_start()

    # Step 3: Fill personal information
    personal_info = UploadDocumentsPage(driver)
    personal_info.upload_passport_photo(PASSPORT_PHOTO)
    personal_info.upload_kra_pin(KRA_PIN)
    personal_info.upload_tax_compliance(TAX_COMPLIANCE)
    personal_info.select_marital_status("Widowed")
    ''' personal_info.select_disability_status(
        is_disabled=True,
        reg_number="NCPWD10009Q"
    )'''
    personal_info.select_disability_status(True, "NCPWD10009Q")
    personal_info.upload_pwd_certificate(PWD_CERTIFICATE)
    personal_info.select_headed_type("female")  # ✅ Added this from previous step
    personal_info.number_of_dependents(3)  # ✅ New field

    # Step 3: Save and continue
    personal_info.click_save_and_continue()

    yield driver

    # print("✅ Personal Information section filled successfully with dependants field.")
@pytest.fixture
def test_additional_information(test_fill_personal_information):
    driver = test_fill_personal_information

    additional_information = AddAdditionalInfo(driver)
    additional_information.fill_additional_info1()
    additional_information.fill_additional_info2()
    additional_information.fill_additional_info3()
    additional_information.click_save_and_continue()

    yield driver

@pytest.fixture
def test_contact_information(test_additional_information):
    driver = test_additional_information

    contact_info = ApplicantContactInformation(driver)
    contact_info.Choose_Country()
    contact_info.Choose_County()
    contact_info.Sub_County()
    contact_info.Choose_Sub_County()
    contact_info.Input_City("Kiambu")
    contact_info.Input_Division("Juja")
    contact_info.Input_Location("Kalimoni")
    contact_info.Input_Sub_Location("Kalimoni")
    contact_info.click_save_and_continue()

    yield driver

@pytest.fixture
def test_employment_income_status(test_contact_information):
    driver = test_contact_information

    employment_status = EmploymentStatus(driver)
    employment_status.choose_employment_status()
    employment_status.input_monthly_income(450000)
    employment_status.upload_tax_return_file(TAX_RETURN)
    employment_status.have_loan_mortgage()
    employment_status.click_save_and_continue()

    yield driver

@pytest.fixture
def test_current_housing_situation(test_employment_income_status):
    driver = test_employment_income_status

    housing_situation = CurrentHousingSituation(driver)
    housing_situation.choose_rent()
    housing_situation.enter_current_residence("Thika")
    housing_situation.choose_county()
    housing_situation.select_county()
    housing_situation.paying_rent()
    housing_situation.enter_current_rent_amount(45000)
    housing_situation.enter_residence_duration(12)
    housing_situation.click_save_and_continue()

    yield driver

@pytest.fixture
def test_housing_preference(test_current_housing_situation):
    driver = test_current_housing_situation

    boma_house_preference = BomaHousingPreference(driver)
    boma_house_preference.click_living_pwd_no()
    boma_house_preference.click_save_and_continue()

    yield driver

@pytest.fixture
def test_mode_of_payment(test_housing_preference):
    driver = test_housing_preference

    mode_of_payment = PrerredModeOfPayment(driver)
    mode_of_payment.select_cash()
    mode_of_payment.evidence_of_cash()
    mode_of_payment.bank_guarantee()
    mode_of_payment.upload_bank_guarantee_file(BANK_UPLOAD)
    mode_of_payment.click_save_and_continue()

    yield driver

@pytest.fixture
def test_application_preview(test_mode_of_payment):
    driver = test_mode_of_payment

    preview_appl = PreviewApplication(driver)
    preview_appl.preview_application()

    yield driver

@pytest.fixture
def test_application_declaration(test_application_preview):
    driver = test_application_preview

    application_declaration = DeclarationOfApplication(driver)
    application_declaration.check_term_conditions()
    application_declaration.check_consent_verification()
    application_declaration.check_understood()
    application_declaration.click_finish()

    yield driver

def test_allocation_agency(test_application_declaration):
    driver = test_application_declaration

    agency_assisted = AgencyThatAssisted(driver)
    agency_assisted.choose_agency_option()
    agency_assisted.enter_referral_code("AH-52QD2MWR")
    agency_assisted.search_referral_code()
    agency_assisted.click_proceed()
    agency_assisted.click_proceed2()
    agency_assisted.upload_allocation_form(ALLOCATION_UPLOAD)
    
    


