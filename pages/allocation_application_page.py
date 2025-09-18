from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait

from locators.locators import PersonalInformation,StartApplication,AdditionalInfo,ApplicantContactInfo,EmploymentAndIncome, \
HousingSituation,HousingPreference, Preview, ApplicationDeclaration,ModeOfPayment,Agency

class StartApplyingPage(BasePage):
    def click_start(self):
        self.click(StartApplication.START)

class UploadDocumentsPage(BasePage):
    '''def upload_file(self, locator, file_path: str):
        """Generic method to upload any document."""
        absolute_path = os.path.abspath(file_path)
        self.type(locator, absolute_path)  # send_keys handles upload'''

    def upload_passport_photo(self, file_path):
        return self.upload_file(PersonalInformation.PASSPORTPHOTO_INPUT, file_path)

    def upload_kra_pin(self, file_path):
        return self.upload_file(PersonalInformation.KRAPIN_INPUT, file_path)

    def upload_tax_compliance(self, file_path):
        return self.upload_file(PersonalInformation.TAXCOMPLIANCE_INPUT, file_path)

    def select_marital_status(self, status):
        if status.lower() == "single":
            self.click(PersonalInformation.SINGLE)
        elif status.lower() == "married":
            self.click(PersonalInformation.MARRIED)
        elif status.lower() == "widowed":
            self.click(PersonalInformation.WIDOWED)

    def select_disability_status(self, is_disabled: bool, reg_number: str = None):
        """Select PWD status and enter reg number only if disabled is True."""
        if is_disabled:
            self.click(PersonalInformation.PWD_YES)
            if not reg_number:
                raise ValueError("PWD registration number is required when disabled is True.")
            self.type(PersonalInformation.PWD_REG_NUMBER, reg_number)
        else:
            self.click(PersonalInformation.PWD_NO)


    def upload_pwd_certificate(self, file_path):
        return self.upload_file(PersonalInformation.PWDCERTIFICATE_INPUT, file_path)

    def select_headed_type(self, headed_type):
        """Selects whether the household is male-headed or female-headed."""
        if headed_type.lower() == "male":
            self.click(PersonalInformation.MALE_HEADED)
        elif headed_type.lower() == "female":
            self.click(PersonalInformation.FEMALE_HEADED)

    def number_of_dependents(self, number):
        self.type(PersonalInformation.NUMBEROFDEPENDANTS, number)
        
    def click_save_and_continue(self):
        self.click(PersonalInformation.SAVE_AND_CONTINUE)

class AddAdditionalInfo(BasePage):
    def fill_additional_info1(self):
        self.click(AdditionalInfo.RECEIVED_DA)

    def fill_additional_info2(self):
        self.click(AdditionalInfo.ALLOCATED_HSE)

    def fill_additional_info3(self):
        self.click(AdditionalInfo.CHANGE_UNIT)

    def click_save_and_continue(self):
        self.click(PersonalInformation.SAVE_AND_CONTINUE)

class ApplicantContactInformation(BasePage):
    def Choose_Country(self):
        self.click(ApplicantContactInfo.COUNTRY)

    def Choose_County(self):
        self.click(ApplicantContactInfo.COUNTY_DROPDOWN)
        self.click(ApplicantContactInfo.COUNTY)

    def Sub_County(self):
        self.click(ApplicantContactInfo.SUB_COUNTY_DROPDOWN)

    def Choose_Sub_County(self):
        self.click(ApplicantContactInfo.SUB_COUNTY)

    def Input_City(self, city):
        self.type(ApplicantContactInfo.CITY, city)

    def Input_Division(self, division):
        self.type(ApplicantContactInfo.DIVISION, division)

    def Input_Location(self, location):
        self.type(ApplicantContactInfo.LOCATION,location)

    def Input_Sub_Location(self, sub_location):
        self.type(ApplicantContactInfo.SUB_LOCATION, sub_location)

    def click_save_and_continue(self):
        self.click(ApplicantContactInfo.SAVE_AND_CONTINUE)

class EmploymentStatus(BasePage):
    def choose_employment_status(self):
        self.click(EmploymentAndIncome.UNEMPLOYED)

    def input_monthly_income(self, Income):
        self.type(EmploymentAndIncome.GROSS_MONTHLY_INCOME, Income)

        ''' def upload_file(self, locator, file_path: str):
            """Generic method to upload any document."""
            absolute_path = os.path.abspath(file_path)
            self.type(locator, absolute_path)'''

    def upload_tax_return_file(self, file_path):
        return self.upload_file(EmploymentAndIncome.TAX_RETURN, file_path)

    def have_loan_mortgage(self):
        self.click(EmploymentAndIncome.MORTGAGE_LOAN)

    def click_save_and_continue(self):
        self.click(ApplicantContactInfo.SAVE_AND_CONTINUE)

class CurrentHousingSituation(BasePage):
    def choose_rent(self):
        self.click(HousingSituation.RENT)

    def enter_current_residence(self, address):
        self.type(HousingSituation.CURRENT_RESIDENCE, address)

    def choose_county(self):
        self.click(HousingSituation.COUNTY_DROPDOWN)

    def select_county(self):
        self.click(HousingSituation.COUNTY)

    def paying_rent(self):
        self.click(HousingSituation.PAY_RENT)

    def enter_current_rent_amount(self, rent_amount):
        self.type(HousingSituation.CURRENT_RENT, rent_amount)

    def enter_residence_duration(self, duration):
        self.type(HousingSituation.DURATION_RESIDENCE, duration)

    def click_save_and_continue(self):
        self.click(ApplicantContactInfo.SAVE_AND_CONTINUE)

class BomaHousingPreference(BasePage):
    def click_living_pwd_no(self):
        self.click(HousingPreference.LIVING_WITH_PWD_NO)

    def click_save_and_continue(self):
        self.click(ApplicantContactInfo.SAVE_AND_CONTINUE) 

class PrerredModeOfPayment(BasePage):
    def select_cash(self):
        self.click(ModeOfPayment.CASH)
    def evidence_of_cash(self):
        self.click(ModeOfPayment.CASH_SAVED)
    def bank_guarantee(self):
        self.click(ModeOfPayment.BANK_GUARANTEE)
        '''def upload_file(self, locator, file_path: str):
            """Generic method to upload any document."""
            absolute_path = os.path.abspath(file_path)
            self.type(locator, absolute_path)'''

    def upload_bank_guarantee_file(self, file_path):
        return self.upload_file(ModeOfPayment.BANK_UPLOAD, file_path)

    def click_save_and_continue(self):
        self.click(ApplicantContactInfo.SAVE_AND_CONTINUE) 

class PreviewApplication(BasePage):
    def preview_application(self):
        self.scroll_and_click(Preview.SAVE_AND_CONTINUE)

class DeclarationOfApplication(BasePage):
    def check_term_conditions(self):
        self.click(ApplicationDeclaration.TERMS_CONDITIONS)

    def check_consent_verification(self):
        self.click(ApplicationDeclaration.CONSENT_VERIFICATION)

    def check_understood(self):
        self.click(ApplicationDeclaration.READ_UNDERSTOOD)

    def click_finish(self):
        self.click(ApplicationDeclaration.FINISH_BTN)

class AgencyThatAssisted(BasePage):
    def choose_agency_option(self):
        self.click(Agency.AGENCY_BTN)

    def enter_referral_code(self, code):
        self.type(Agency.REFERRAL_CODE, code)

    def search_referral_code(self):
        self.click(Agency.SEARCH)
    
    def click_proceed(self):
        self.click(Agency.PROCEED)

    def click_proceed2(self):
        self.click(Agency.PROCEED2)

    '''def click_allocation_upload(self):
        self.click(Agency.ALLOCATION_UPLOAD)'''

    '''def upload_file(self, locator, file_path: str):
        """Generic method to upload any document."""
        absolute_path = os.path.abspath(file_path)
        self.type(locator, absolute_path)'''

    def upload_allocation_form(self, file_path):
        return self.upload_file(Agency.ALLOCATION_UPLOAD, file_path)



        