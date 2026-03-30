console.log("Frontend loaded – ready to connect to backend");

// We'll add real login fetch here in the next step
document.getElementById('loginForm').addEventListener('submit', async (e) => {
  e.preventDefault();

  const email = document.getElementById('email').value;
  const password = document.getElementById('password').value;

  const formData = new FormData();
  formData.append('username', email);
  formData.append('password', password);

  try {
    const res = await fetch('http://localhost:8000/auth/login', {
      method: 'POST',
      body: formData
    });

    if (!res.ok) {
      const err = await res.json();
      alert(err.detail || 'Login failed');
      return;
    }

    const data = await res.json();
    localStorage.setItem('token', data.access_token);

    // Simple role redirect (expand later)
    alert('Login successful! Token saved.');
    // window.location.href = 'dashboard-admin.html';  // or based on role from token decode

  } catch (err) {
    alert('Network error: ' + err.message);
  }
});