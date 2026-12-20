# Voting Management System on a Simple Blockchain

A menu-driven Python console application for registering candidates and voters, casting votes, and storing vote transactions in a SHA-256 hash-linked blockchain.

## Project Overview

The Voting Management System demonstrates the fundamental concepts of blockchain technology using Python. It allows users to register candidates and voters, cast votes, prevent double voting, display blockchain transactions, and validate blockchain integrity.

## Features

- Menu-driven console application
- Candidate registration
- Voter registration
- Vote casting
- Duplicate candidate ID prevention
- Duplicate voter ID prevention
- Double voting prevention
- SHA-256 hashing
- Blockchain transaction storage
- Blockchain integrity validation
- Input validation and error handling

## Requirements

- Python 3.8 or newer
- No external packages required
- VS Code or any Python IDE

## Project Structure

```text
Assignment 1 Voting system/
│
├── Assignment 1 Screenshot/
│   ├── Screenshot 2026-12-18 122348.png
│   ├── Screenshot 2026-12-18 122429.png
│   ├── Screenshot 2026-12-18 122516.png
│   ├── Screenshot 2026-12-18 122637.png
│   ├── Screenshot 2026-12-18 122707.png
│   ├── Screenshot 2026-12-18 122759.png
│   ├── Screenshot 2026-12-18 122837.png
│   └── Screenshot 2026-12-18 122854.png
│
├── main.py
├── test_voting.py
└── README.md
```

## How to Run

Open the project folder in VS Code and execute the following command in the terminal:

```bash
python main.py
```

## Application Menu

```text
=== BLOCKCHAIN VOTING SYSTEM ===

1. Add Candidate
2. Add Voter
3. Cast Vote
4. Print Blockchain
5. Validate Chain
6. Exit

Enter your choice:
```

The menu repeats until the Exit option is selected. IDs are case-insensitive and cannot be duplicated. Unregistered voters, unknown candidates, empty inputs, and repeat votes are rejected.

## Example Execution

1. Register candidate DEEP with Candidate ID `C001`.
2. Register voter MEET with Voter ID `V001`.
3. Cast a vote using Voter ID `V001` and Candidate ID `C001`.
4. Attempt to vote again using the same Voter ID.
5. Print the blockchain to display stored transactions and hashes.
6. Validate the blockchain integrity.
7. Exit the application.

## System Architecture

- **Candidate:** Stores candidate ID and candidate name.
- **Voter:** Stores voter ID, voter name, and voting status.
- **Block:** Stores transaction details, timestamp, index, previous hash, and current SHA-256 hash.
- **Blockchain:** Manages the genesis block, new blocks, transaction display, and integrity validation.
- **VotingSystem:** Manages registration, voting rules, input validation, and the menu loop.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| hashlib | SHA-256 hash generation |
| datetime | Block timestamp generation |
| json | Transaction data serialization |
| dataclasses | Entity and block management |
| unittest | Automated testing |
| GitHub | Source code management |
| VS Code | Development environment |

---

## Output Screenshots

The following screenshots demonstrate the actual execution and functionality of the Blockchain Voting Management System.

### 1. Main Menu

The application displays six menu options for managing candidates, voters, voting, and blockchain operations.

![Main Menu](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122348.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122348.png)

---

### 2. Add Candidate

Candidate DEEP with Candidate ID C001 is registered successfully.

**Input:**

- Candidate ID: C001
- Candidate Name: DEEP

**Output:** Candidate added successfully!

![Add Candidate](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122429.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122429.png)

---

### 3. Add Voter

Voter MEET with Voter ID V001 is registered successfully.

**Input:**

- Voter ID: V001
- Voter Name: MEET

**Output:** Voter added successfully!

![Add Voter](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122516.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122516.png)

---

### 4. Cast Vote

Voter V001 successfully casts a vote for Candidate C001. A new block containing the vote transaction is added to the blockchain.

**Input:**

- Voter ID: V001
- Candidate ID: C001

**Output:** Vote cast successfully! New block added.

![Cast Vote](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122637.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122637.png)

---

### 5. Double Voting Prevention

The system prevents the same voter from casting a second vote.

**Input:**

- Voter ID: V001
- Candidate ID: C001

**Output:** Error: Voter has already voted!

This demonstrates that the system successfully prevents double voting.

![Double Voting Prevention](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122707.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122707.png)

---

### 6. Print Blockchain

The system displays the Genesis Block and vote transaction block.

The blockchain output includes:

- Block index
- Timestamp
- Transaction details
- Previous block hash
- Current SHA-256 hash

![Print Blockchain](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122759.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122759.png)

---

### 7. Validate Blockchain

The system checks the integrity of the blockchain by validating block hashes and previous-hash links.

**Output:** Blockchain is valid!

![Validate Blockchain](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122837.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122837.png)

---

### 8. Exit Program

The application exits successfully when the user selects option 6.

**Output:** Goodbye!

![Exit Program](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122854.png)

[View Full Screenshot](./Assignment%201%20Screenshot/Screenshot%202026-12-18%20122854.png)

---

## Testing

Run the automated tests using the following command:

```bash
python -m unittest -v
```

The tests cover:

- Duplicate candidate IDs
- Duplicate voter IDs
- Successful vote casting
- Double voting prevention
- Unknown candidate and voter IDs
- Empty input validation
- Genesis block integrity
- Blockchain tampering detection
- Broken previous-hash links
- Menu loop functionality

## Execution Results

| No. | Feature | Status |
|---|---|---|
| 1 | Menu-Driven Application | Passed |
| 2 | Candidate Registration | Passed |
| 3 | Voter Registration | Passed |
| 4 | Vote Casting | Passed |
| 5 | Double Voting Prevention | Passed |
| 6 | Blockchain Printing | Passed |
| 7 | Blockchain Validation | Passed |
| 8 | Exit Program | Passed |

## Limitations

This project is an educational prototype designed to demonstrate blockchain fundamentals.

- Data is stored in memory and resets when the application exits.
- Admin menu actions are not authenticated.
- Votes are not anonymous.
- The system does not implement distributed consensus.
- A party able to rewrite and rehash the entire chain could evade local hash validation.

## Future Enhancements

- Database integration for permanent data storage.
- Admin and voter authentication.
- Graphical user interface.
- Anonymous voting mechanisms.
- Distributed blockchain implementation.
- Automatic election result calculation.

## Conclusion

The Blockchain Voting Management System successfully demonstrates candidate registration, voter registration, vote casting, double voting prevention, blockchain storage, SHA-256 hashing, and blockchain validation through a menu-driven Python console application.

All six menu options have been executed successfully, and the output screenshots demonstrate the working functionality of the system.

This project provides a practical understanding of blockchain fundamentals, hash-linked transactions, data integrity, and voting management using Python.

---

**Assignment 1: Voting Management System on a Simple Blockchain**
