// Test script to verify signup functionality
const { spawn } = require('child_process');

console.log('Testing signup functionality...');

// Simulate the signup request that the frontend would make
const testData = {
  email: 'testuser@example.com',
  name: 'Test User',
  password: 'SecurePassword123!'
};

// Using curl to simulate the frontend API call
const curlArgs = [
  '-X', 'POST',
  'http://localhost:8000/auth/register',
  '-H', 'Content-Type: application/json',
  '-d', JSON.stringify(testData)
];

const curl = spawn('curl', curlArgs);

curl.stdout.on('data', (data) => {
  console.log(`Response: ${data}`);
});

curl.stderr.on('data', (data) => {
  console.error(`Error: ${data}`);
});

curl.on('close', (code) => {
  console.log(`Curl process exited with code ${code}`);
});