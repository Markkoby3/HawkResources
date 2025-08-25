#!/usr/bin/env python3
"""
HawkResource Backend API Test Suite
Tests all authentication, resource management, and category endpoints
"""

import requests
import json
import os
from datetime import datetime

# Get backend URL from environment
BACKEND_URL = "https://campusreach.preview.emergentagent.com/api"

class HawkResourceTester:
    def __init__(self):
        self.base_url = BACKEND_URL
        self.auth_token = None
        self.test_results = []
        
    def log_test(self, test_name, success, message, details=None):
        """Log test results"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "details": details
        }
        self.test_results.append(result)
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name} - {message}")
        if details and not success:
            print(f"   Details: {details}")
    
    def test_health_check(self):
        """Test API health check endpoint"""
        try:
            response = requests.get(f"{self.base_url}/")
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "version" in data:
                    self.log_test("Health Check", True, "API is running and responding correctly")
                    return True
                else:
                    self.log_test("Health Check", False, "API response missing expected fields", data)
                    return False
            else:
                self.log_test("Health Check", False, f"API returned status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Health Check", False, f"Failed to connect to API: {str(e)}")
            return False
    
    def test_login_valid_credentials(self):
        """Test login with valid RA credentials"""
        try:
            login_data = {
                "username": "ra",
                "password": "admin123"
            }
            
            response = requests.post(f"{self.base_url}/auth/login", json=login_data)
            
            if response.status_code == 200:
                data = response.json()
                if "access_token" in data and "token_type" in data and "user" in data:
                    self.auth_token = data["access_token"]
                    user_info = data["user"]
                    if user_info.get("username") == "ra" and user_info.get("role") == "RA":
                        self.log_test("Valid Login", True, "Successfully authenticated RA user")
                        return True
                    else:
                        self.log_test("Valid Login", False, "User info incorrect", user_info)
                        return False
                else:
                    self.log_test("Valid Login", False, "Login response missing required fields", data)
                    return False
            else:
                self.log_test("Valid Login", False, f"Login failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Valid Login", False, f"Login request failed: {str(e)}")
            return False
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        try:
            login_data = {
                "username": "invalid_user",
                "password": "wrong_password"
            }
            
            response = requests.post(f"{self.base_url}/auth/login", json=login_data)
            
            if response.status_code == 401:
                self.log_test("Invalid Login", True, "Correctly rejected invalid credentials")
                return True
            else:
                self.log_test("Invalid Login", False, f"Expected 401, got {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Invalid Login", False, f"Invalid login test failed: {str(e)}")
            return False
    
    def test_auth_me_endpoint(self):
        """Test /auth/me endpoint with valid token"""
        if not self.auth_token:
            self.log_test("Auth Me", False, "No auth token available")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            response = requests.get(f"{self.base_url}/auth/me", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "username" in data and "role" in data and data["username"] == "ra":
                    self.log_test("Auth Me", True, "Successfully retrieved user info")
                    return True
                else:
                    self.log_test("Auth Me", False, "User info incorrect", data)
                    return False
            else:
                self.log_test("Auth Me", False, f"Auth me failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Auth Me", False, f"Auth me request failed: {str(e)}")
            return False
    
    def test_protected_endpoint_without_auth(self):
        """Test protected endpoint without authentication"""
        try:
            test_resource = {
                "name": "Test Resource",
                "description": "Test description",
                "category": "Test",
                "phone": "123-456-7890"
            }
            
            response = requests.post(f"{self.base_url}/resources", json=test_resource)
            
            if response.status_code == 403:
                self.log_test("Protected Without Auth", True, "Correctly rejected unauthenticated request")
                return True
            else:
                self.log_test("Protected Without Auth", False, f"Expected 403, got {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Protected Without Auth", False, f"Protected endpoint test failed: {str(e)}")
            return False
    
    def test_get_all_resources(self):
        """Test GET /resources endpoint (public)"""
        try:
            response = requests.get(f"{self.base_url}/resources")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) >= 10:
                    # Check if we have the expected default resources
                    resource_names = [r.get("name", "") for r in data]
                    expected_resources = ["Campus Police", "Accessibility Resource Center (ARC)", "Braves Resource Center"]
                    
                    found_resources = [name for name in expected_resources if name in resource_names]
                    if len(found_resources) >= 2:
                        self.log_test("Get All Resources", True, f"Retrieved {len(data)} resources including default ones")
                        return True
                    else:
                        self.log_test("Get All Resources", False, f"Missing expected default resources", resource_names)
                        return False
                else:
                    self.log_test("Get All Resources", False, f"Expected list with 10+ resources, got {len(data) if isinstance(data, list) else 'non-list'}", data)
                    return False
            else:
                self.log_test("Get All Resources", False, f"Get resources failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Get All Resources", False, f"Get resources request failed: {str(e)}")
            return False
    
    def test_create_resource(self):
        """Test POST /resources endpoint (authenticated)"""
        if not self.auth_token:
            self.log_test("Create Resource", False, "No auth token available")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            test_resource = {
                "name": "Test Academic Resource",
                "description": "A test resource for academic support",
                "category": "Academic Support",
                "phone": "910-555-0123",
                "location": "Test Building Room 101",
                "isEmergency": False
            }
            
            response = requests.post(f"{self.base_url}/resources", json=test_resource, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "id" in data and data.get("name") == test_resource["name"]:
                    self.created_resource_id = data["id"]
                    self.log_test("Create Resource", True, "Successfully created new resource")
                    return True
                else:
                    self.log_test("Create Resource", False, "Created resource missing expected fields", data)
                    return False
            else:
                self.log_test("Create Resource", False, f"Create resource failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Create Resource", False, f"Create resource request failed: {str(e)}")
            return False
    
    def test_update_resource(self):
        """Test PUT /resources/{id} endpoint (authenticated)"""
        if not self.auth_token:
            self.log_test("Update Resource", False, "No auth token available")
            return False
        
        if not hasattr(self, 'created_resource_id'):
            self.log_test("Update Resource", False, "No resource ID available for update")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            update_data = {
                "description": "Updated test resource description",
                "phone": "910-555-9999"
            }
            
            response = requests.put(f"{self.base_url}/resources/{self.created_resource_id}", 
                                  json=update_data, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("description") == update_data["description"] and data.get("phone") == update_data["phone"]:
                    self.log_test("Update Resource", True, "Successfully updated resource")
                    return True
                else:
                    self.log_test("Update Resource", False, "Updated resource doesn't reflect changes", data)
                    return False
            else:
                self.log_test("Update Resource", False, f"Update resource failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Update Resource", False, f"Update resource request failed: {str(e)}")
            return False
    
    def test_delete_resource(self):
        """Test DELETE /resources/{id} endpoint (authenticated)"""
        if not self.auth_token:
            self.log_test("Delete Resource", False, "No auth token available")
            return False
        
        if not hasattr(self, 'created_resource_id'):
            self.log_test("Delete Resource", False, "No resource ID available for deletion")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            response = requests.delete(f"{self.base_url}/resources/{self.created_resource_id}", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "deleted" in data["message"].lower():
                    self.log_test("Delete Resource", True, "Successfully deleted resource")
                    return True
                else:
                    self.log_test("Delete Resource", False, "Delete response unexpected", data)
                    return False
            else:
                self.log_test("Delete Resource", False, f"Delete resource failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Delete Resource", False, f"Delete resource request failed: {str(e)}")
            return False
    
    def test_get_categories(self):
        """Test GET /categories endpoint"""
        try:
            response = requests.get(f"{self.base_url}/categories")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    # Check if "All" category is first
                    if data[0].get("name") == "All":
                        category_names = [c.get("name", "") for c in data]
                        expected_categories = ["Emergency", "Academic Support", "Student Support", "Health & Wellness"]
                        
                        found_categories = [name for name in expected_categories if name in category_names]
                        if len(found_categories) >= 3:
                            self.log_test("Get Categories", True, f"Retrieved {len(data)} categories including 'All' and defaults")
                            return True
                        else:
                            self.log_test("Get Categories", False, f"Missing expected categories", category_names)
                            return False
                    else:
                        self.log_test("Get Categories", False, "'All' category not first", data)
                        return False
                else:
                    self.log_test("Get Categories", False, f"Expected non-empty list, got {type(data)}", data)
                    return False
            else:
                self.log_test("Get Categories", False, f"Get categories failed with status {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Get Categories", False, f"Get categories request failed: {str(e)}")
            return False
    
    def test_invalid_resource_operations(self):
        """Test operations with invalid resource IDs"""
        if not self.auth_token:
            self.log_test("Invalid Resource Operations", False, "No auth token available")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            invalid_id = "invalid_resource_id"
            
            # Test update with invalid ID
            update_response = requests.put(f"{self.base_url}/resources/{invalid_id}", 
                                         json={"name": "test"}, headers=headers)
            
            # Test delete with invalid ID
            delete_response = requests.delete(f"{self.base_url}/resources/{invalid_id}", headers=headers)
            
            if update_response.status_code == 400 and delete_response.status_code == 400:
                self.log_test("Invalid Resource Operations", True, "Correctly rejected invalid resource IDs")
                return True
            else:
                self.log_test("Invalid Resource Operations", False, 
                            f"Expected 400 for both operations, got {update_response.status_code} and {delete_response.status_code}")
                return False
        except Exception as e:
            self.log_test("Invalid Resource Operations", False, f"Invalid resource operations test failed: {str(e)}")
            return False
    
    def test_create_resource_missing_fields(self):
        """Test creating resource with missing required fields"""
        if not self.auth_token:
            self.log_test("Create Resource Missing Fields", False, "No auth token available")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
            incomplete_resource = {
                "name": "Incomplete Resource"
                # Missing required fields: category, phone
            }
            
            response = requests.post(f"{self.base_url}/resources", json=incomplete_resource, headers=headers)
            
            if response.status_code == 422:  # Validation error
                self.log_test("Create Resource Missing Fields", True, "Correctly rejected resource with missing fields")
                return True
            else:
                self.log_test("Create Resource Missing Fields", False, 
                            f"Expected 422 validation error, got {response.status_code}", response.text)
                return False
        except Exception as e:
            self.log_test("Create Resource Missing Fields", False, f"Missing fields test failed: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all test cases"""
        print("🚀 Starting HawkResource Backend API Tests")
        print("=" * 60)
        
        # Health check first
        if not self.test_health_check():
            print("❌ API health check failed - stopping tests")
            return False
        
        # Authentication tests
        print("\n🔐 Authentication Tests")
        print("-" * 30)
        self.test_login_valid_credentials()
        self.test_login_invalid_credentials()
        self.test_auth_me_endpoint()
        self.test_protected_endpoint_without_auth()
        
        # Resource management tests
        print("\n📚 Resource Management Tests")
        print("-" * 30)
        self.test_get_all_resources()
        self.test_create_resource()
        self.test_update_resource()
        self.test_delete_resource()
        
        # Categories tests
        print("\n📂 Categories Tests")
        print("-" * 30)
        self.test_get_categories()
        
        # Data validation tests
        print("\n✅ Data Validation Tests")
        print("-" * 30)
        self.test_invalid_resource_operations()
        self.test_create_resource_missing_fields()
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        if total - passed > 0:
            print("\n❌ Failed Tests:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"  - {result['test']}: {result['message']}")
        
        return passed == total

if __name__ == "__main__":
    tester = HawkResourceTester()
    success = tester.run_all_tests()
    
    if success:
        print("\n🎉 All tests passed!")
        exit(0)
    else:
        print("\n💥 Some tests failed!")
        exit(1)