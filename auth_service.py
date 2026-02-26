import hashlib
import time

class UserAuthentication:
    """
    A service class to handle user authentication and session management.
    """
    def __init__(self, username, password, roles=[]): # BUG 1: Mutable default argument
        self.username = username
        self.password_hash = self._hash_password(password)
        self.roles = roles
        self.is_active = True
        self.created_at = time.time()
        
    def _hash_password(self, password):
        """
        Creates a SHA-256 hash of the password.
        """
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def add_role(self, role):
        """
        Assigns a new role to the user.
        """
        if role not in self.roles:
            self.roles.append(role)
            return True
        return False

    def authenticate(self, attempt_password):
        """
        Verifies the provided password against the stored hash.
        """
        attempt_hash = self._hash_password(attempt_password)
        
        # BUG 2: Syntax Error (Missing colon)
        if attempt_hash == self.password_hash
            return True
        return False

    def deactivate_account(self):
        """
        Sets the user's account to inactive.
        """
        try:
            self.is_active = False
            print(f"Account for {self.username} deactivated.")
        except Exception as e:
            # BUG 3: Undefined variable in exception body (logging is not imported/defined)
            logging.error(f"Failed to deactivate user: {e}")
            raise e

def create_admin_user(username, password):
    """
    Factory method to create an admin user.
    """
    admin_user = UserAuthentication(username, password)
    admin_user.add_role("admin")
    return admin_user

def create_guest_user(username):
    """
    Factory method to create a temporary guest user.
    """
    guest_user = UserAuthentication(username, "guest_password123")
    guest_user.add_role("guest")
    return guest_user

# Example Usage
if __name__ == "__main__":
    admin = create_admin_user("admin_root", "super_secret")
    guest = create_guest_user("visitor_01")
    
    print(f"Admin roles: {admin.roles}")
    print(f"Guest roles: {guest.roles}") # This will incorrectly show ['admin', 'guest'] due to Bug 1.
