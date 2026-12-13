
export interface UserAccount {
  name: string;
  email: string;
  password: string;
}

const ACCOUNT_KEY = "marketmind_account";
const SESSION_KEY = "marketmind_session";

export function registerUser(account: UserAccount): void {
  localStorage.setItem(ACCOUNT_KEY, JSON.stringify(account));
  localStorage.setItem(
    SESSION_KEY,
    JSON.stringify({
      name: account.name,
      email: account.email,
    })
  );
}

export function loginUser(
  email: string,
  password: string
): { success: boolean; message: string } {
  const savedAccount = localStorage.getItem(ACCOUNT_KEY);

  if (!savedAccount) {
    return {
      success: false,
      message: "No account found. Please create an account first.",
    };
  }

  const account: UserAccount = JSON.parse(savedAccount);

  if (
    account.email.toLowerCase() !== email.trim().toLowerCase() ||
    account.password !== password
  ) {
    return {
      success: false,
      message: "Incorrect email or password.",
    };
  }

  localStorage.setItem(
    SESSION_KEY,
    JSON.stringify({
      name: account.name,
      email: account.email,
    })
  );

  return { success: true, message: "Login successful." };
}

export function logoutUser(): void {
  localStorage.removeItem(SESSION_KEY);
}

export function isAuthenticated(): boolean {
  return localStorage.getItem(SESSION_KEY) !== null;
}
