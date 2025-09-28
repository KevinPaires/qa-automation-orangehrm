# OrangeHRM Test Automation Framework

A comprehensive Selenium-based test automation framework for OrangeHRM system testing, focusing on user account management operations (Create, Read, Update, Delete).

## 🚀 Project Overview

This framework automates testing of the OrangeHRM Admin module, specifically user account management functionality. It implements the Page Object Model (POM) design pattern and follows best practices for maintainable and scalable test automation.

### Key Features
- **Page Object Model Architecture**: Clean separation of page logic and test logic
- **Comprehensive Test Coverage**: CRUD operations for user accounts
- **Boundary Value Testing**: Username validation (5-40 characters)
- **Password Strength Validation**: UI validation for password security levels
- **Cross-browser Support**: Chrome WebDriver integration
- **Detailed Reporting**: HTML test reports with pytest-html

## 📁 Project Structure

```
QA_automation_orangeHRM/
├── pages/
│   ├── __init__.py
│   ├── base_page.py          # CreateAccountPage class with all locators and methods
│   └── login_page.py         # LoginPage class for authentication
├── tests/
│   ├── __init__.py
│   ├── test_create_account.py    # Account creation tests
│   ├── test_update_account.py    # Account modification tests
│   ├── test_delete_account.py    # Account deletion tests
│   └── test_login.py             # Authentication tests
├── utils/
│   ├── __init__.py
│   ├── config.py             # Configuration settings
│   └── test_data.py          # Test data constants
├── requirements.txt          # Project dependencies
├── pytest.ini              # Pytest configuration
└── README.md               # Project documentation
```

## 🛠 Technology Stack

- **Python 3.9+**: Programming language
- **Selenium 4.23.1**: Web automation framework
- **Pytest 8.3.2**: Testing framework
- **pytest-html 4.1.1**: HTML reporting
- **python-dotenv 1.0.1**: Environment variable management
- **Chrome WebDriver**: Browser automation

## 📋 Prerequisites

- Python 3.9 or higher
- Google Chrome browser
- ChromeDriver (automatically managed by Selenium 4+)
- Access to OrangeHRM test environment

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/KevinPaires/QA_Automation_OrangeHRM.git
   cd QA_automation_orangeHRM
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure test environment**:
   - Update `utils/config.py` with your OrangeHRM URL
   - Update `utils/test_data.py` with valid credentials

## 🧪 Test Categories

### 1. Account Creation Tests (`test_create_account.py`)
- **Positive Tests**: Valid username lengths (5, 6, 8, 39, 40 characters)
- **Negative Tests**: Invalid username lengths (2, 4, empty, 41, 50 characters)
- **Password Strength Tests**: Very Weak, Weak, Better, Strong, Strongest

### 2. Account Update Tests (`test_update_account.py`)
- **Username Updates**: Boundary value testing (5-40 characters)
- **Password Updates**: Change password functionality
- **Validation Tests**: Error message verification for invalid inputs

### 3. Account Deletion Tests (`test_delete_account.py`)
- **Single Account Deletion**: Individual account removal
- **Bulk Deletion**: Multiple account selection and deletion
- **Cancel Deletion**: Verification of cancel functionality

### 4. Authentication Tests (`test_login.py`)
- **Valid Login**: Successful authentication
- **Invalid Login**: Error message validation

## 🏃‍♂️ Running Tests

### Run All Tests
```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### Run Specific Test Suite
```bash
# Account creation tests only
pytest tests/test_create_account.py -v

# Account update tests only
pytest tests/test_update_account.py -v

# Account deletion tests only
pytest tests/test_delete_account.py -v

# Login tests only
pytest tests/test_login.py -v
```

### Run Tests with Specific Markers
```bash
# Run only positive test cases (if markers are implemented)
pytest -m positive -v

# Run only negative test cases (if markers are implemented)
pytest -m negative -v
```

### Generate HTML Report
```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

## 📊 Test Data Management

The framework uses centralized test data management through `utils/test_data.py`:

```python
# Example test data structure
USERNAME = "Admin"
PASSWORD = "admin123"

# Account creation test data
CREATE_ACCOUNT_USERNAME_5_CHARS = "user1"
CREATE_ACCOUNT_USERNAME_8_CHARS = "testuser"
CREATE_ACCOUNT_USERNAME_40_CHARS = "a" * 40

# Password strength test data
CREATE_ACCOUNT_PASSWORD_WEAK = "123"
CREATE_ACCOUNT_PASSWORD_STRONG = "StrongPass123!"
```

## 🎯 Key Testing Scenarios

### Boundary Value Analysis
- **Username Length**: 2, 4, 5, 6, 8, 39, 40, 41, 50 characters
- **Valid Range**: 5-40 characters
- **Invalid Range**: <5 or >40 characters

### Equivalence Partitioning
- **Valid Usernames**: 5-40 character strings
- **Invalid Short**: <5 characters
- **Invalid Long**: >40 characters
- **Empty Fields**: Null/empty input validation

### Password Strength Validation
- Very Weak: Simple passwords
- Weak: Basic passwords
- Better: Improved complexity
- Strong: Good security standards
- Strongest: Maximum security

## 🔧 Configuration

### Browser Configuration
The framework uses Chrome WebDriver with the following default settings:
- Maximized window
- Implicit wait handling
- Cookie management for session cleanup

### Test Environment Setup
```python
# config.py example
BASE_URL = "https://your-orangehrm-instance.com"
TIMEOUT = 10
IMPLICIT_WAIT = 5
```

## 📈 Reporting

The framework generates detailed HTML reports including:
- Test execution summary
- Pass/fail status for each test
- Error screenshots (if configured)
- Execution time metrics
- Browser and environment details

## 🐛 Troubleshooting

### Common Issues

1. **Browser doesn't close after tests**:
   - Ensure `teardown_class` is properly implemented
   - Check for proper driver.quit() calls

2. **Login failures between tests**:
   - Verify `teardown_method` clears cookies
   - Check session management implementation

3. **Element not found errors**:
   - Verify locators in `base_page.py`
   - Ensure proper wait conditions

4. **Test data conflicts**:
   - Check for unique username generation
   - Verify test data isolation

5. **Language switched to Chinese**:
   - From the left sidebar, click 管理员 (Admin)
   - At the top of that page, look for the submenu 设置 (Configuration/Settings)
   - Under it, click 本地化 (Localization)
   - You'll see a dropdown for Language
   - Switch it to English (United States)
   - Click 保存 (Save)

6. **Language switched to Spanish**:
   - From the left sidebar, click Administrador (Admin)
   - At the top of that page, look for the submenu Configuración (Configuration/Settings)
   - Under it, click Localización (Localization)
   - You'll see a dropdown for Idioma predeterminado (Default Language)
   - Switch it to English (United States)
   - Click Guardar (Save)

### Debug Mode
```bash
# Run with verbose output and no capture
pytest tests/ -v -s --tb=short

# Run single test with maximum detail
pytest tests/test_create_account.py::TestCreatingAccount::test_create_valid_account_8_chars -v -s
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-test`)
3. Follow POM design patterns
4. Add comprehensive test documentation
5. Submit pull request with detailed description

## 🧩 Implementation Notes & Technical Challenges

While building this framework, several OrangeHRM-specific challenges emerged that required non-standard solutions:

### 1. Toast Message Assertion Issues
- **Problem**: Success/failure toast notifications disappear too quickly to reliably capture for assertions
- **Debugging Attempts**: 
  - Tried various explicit waits (`visibility_of_element_located`, `presence_of_element_located`)
  - Attempted screenshot capture at different timing intervals
  - Used JavaScript execution to detect toast elements
- **Solution**: Implemented **container counting strategy** - validate operations by counting account entries in the admin table before/after operations instead of relying on ephemeral toast messages
- **Code Impact**: `get_container_count()` method used for deletion verification

### 2. Slow UI Loading & Asynchronous Operations  
- **Problem**: OrangeHRM's UI has inconsistent rendering times where elements become "clickable" before being functionally ready
- **Specific Cases**:
  - Employee hints dropdown: API calls to fetch employee suggestions
  - Form submissions: Backend processing without frontend loading indicators
  - Search operations: Results population timing varies
- **Solution**: Strategic `time.sleep()` statements where explicit waits proved insufficient
- **Technical Debt**: These are documented for future enhancement with smarter wait conditions based on application state

### 3. Input Field Behavioral Anomalies
- **Problem**: Certain input fields (specifically username update fields) would duplicate text when using standard `send_keys()`
- **Root Cause**: OrangeHRM's JavaScript event handlers interfere with Selenium's input simulation
- **Solution**: Used **JavaScript execution** for direct DOM manipulation:
  ```python
  self.driver.execute_script("""
      arguments[0].value = '';
      arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
      arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
  """, input_element)
  ```
- **Result**: Reliable input handling for problematic fields

### 4. Language Localization Issues
- **Problem**: OrangeHRM demo environment occasionally switches to Chinese or Spanish, breaking all locator strategies
- **Solution**: Manual language reset required (see Troubleshooting section)
- **Prevention**: Locators designed to be somewhat language-agnostic where possible

### Strategic Use of Sleep Statements
```python
# Employee hints dropdown - API call timing
time.sleep(3)  # Waiting for employee suggestions to populate

# Form processing delays  
time.sleep(1-2)  # Backend processing without UI feedback
```

**Why explicit waits weren't sufficient:**
- No reliable DOM indicators for async operation completion
- Third-party application limitations beyond framework control  
- Prioritized test stability over theoretical automation purity

These workarounds reflect real-world challenges in automating legacy enterprise applications and demonstrate adaptive problem-solving when ideal solutions aren't feasible.

## 📝 Best Practices Implemented

- **Page Object Model**: Clean separation of concerns
- **DRY Principle**: Reusable methods and utilities
- **Explicit Waits**: Primary strategy with strategic sleep fallbacks
- **Session Management**: Proper setup/teardown with cookie clearing
- **Data-Driven Testing**: Centralized test data management
- **Error Handling**: Comprehensive exception management with fallback strategies

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For questions or support, please create an issue in the project repository.

---

**Note**: This framework is designed for testing purposes only. Ensure you have proper authorization before running tests against any OrangeHRM instance.
