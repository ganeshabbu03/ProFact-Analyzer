# Testing Guide

This project includes a sample PDF `sample_contract.pdf` for testing the deduction engine.

## Sample 1: sample_contract.pdf

**File:** Located in the root directory.

**Description:** A simple coherent legal contract between Acme Corp and Beta Ltd.

**Recommended Pointers (Copy & Paste these):**
1. `Who are the parties involved?`
2. `What are the payment terms?`
3. `Effective Date`
4. `Total contract value`
5. `Scope of Work`

## How to Test
1. Ensure Backend is running (`python -m uvicorn main:app --reload --port 8000` in `/backend`).
2. Ensure Frontend is running (`npm run dev` in `/frontend`).
3. Go to `http://localhost:3000`.
4. Drag and drop `sample_contract.pdf`.
5. Enter the pointers above one by one.
6. Click "Initiate Extraction".
