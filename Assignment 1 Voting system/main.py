"""Educational, in-memory blockchain voting system."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import json


@dataclass
class Candidate:
    candidate_id: str
    name: str


@dataclass
class Voter:
    voter_id: str
    name: str
    has_voted: bool = False


@dataclass
class Block:
    index: int
    transaction: dict
    previous_hash: str
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    hash: str = field(init=False)

    def __post_init__(self):
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = dict(index=self.index, transaction=self.transaction,
                    previous_hash=self.previous_hash, timestamp=self.timestamp)
        return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [Block(0, {'type': 'genesis'}, '0')]

    def add_block(self, transaction):
        if not self.validate_chain():
            raise ValueError('Cannot append to an invalid blockchain.')
        self.chain.append(Block(len(self.chain), dict(transaction), self.chain[-1].hash))

    def validate_chain(self):
        if not self.chain:
            return False
        for i, block in enumerate(self.chain):
            expected_previous = '0' if i == 0 else self.chain[i - 1].hash
            if (block.index != i or block.previous_hash != expected_previous
                    or block.hash != block.calculate_hash()):
                return False
        return self.chain[0].transaction == {'type': 'genesis'}

    def print_chain(self):
        for block in self.chain:
            print(f'\n--- Block {block.index} ---')
            print(f'Timestamp:     {block.timestamp}')
            print(f'Transaction:   {json.dumps(block.transaction)}')
            print(f'Previous hash: {block.previous_hash}')
            print(f'Hash:          {block.hash}')


class VotingSystem:
    def __init__(self):
        self.candidates = {}
        self.voters = {}
        self.blockchain = Blockchain()

    @staticmethod
    def clean(value):
        value = value.strip()
        if not value:
            raise ValueError('ID and name cannot be empty.')
        return value

    def add_candidate(self, candidate_id, name):
        candidate_id, name = self.clean(candidate_id).upper(), self.clean(name)
        if candidate_id in self.candidates:
            raise ValueError('Candidate ID already exists.')
        self.candidates[candidate_id] = Candidate(candidate_id, name)

    def add_voter(self, voter_id, name):
        voter_id, name = self.clean(voter_id).upper(), self.clean(name)
        if voter_id in self.voters:
            raise ValueError('Voter ID already exists.')
        self.voters[voter_id] = Voter(voter_id, name)

    def cast_vote(self, voter_id, candidate_id):
        voter_id, candidate_id = self.clean(voter_id).upper(), self.clean(candidate_id).upper()
        if voter_id not in self.voters:
            raise ValueError('Voter not registered.')
        if candidate_id not in self.candidates:
            raise ValueError('Candidate not found.')
        if self.voters[voter_id].has_voted:
            raise ValueError('Voter has already voted!')
        self.blockchain.add_block({'type': 'vote', 'voter_id': voter_id,
                                   'candidate_id': candidate_id})
        self.voters[voter_id].has_voted = True

    def run_menu(self):
        while True:
            print('\n=== BLOCKCHAIN VOTING SYSTEM ===\n1. Add Candidate\n2. Add Voter\n3. Cast Vote\n4. Print Blockchain\n5. Validate Chain\n6. Exit')
            try:
                choice = input('Enter your choice: ').strip()
                if choice == '1':
                    self.add_candidate(input('Candidate ID: '), input('Candidate name: '))
                    print('Candidate added successfully!')
                elif choice == '2':
                    self.add_voter(input('Voter ID: '), input('Voter name: '))
                    print('Voter added successfully!')
                elif choice == '3':
                    if not self.candidates or not self.voters:
                        print('Register at least one candidate and voter first.')
                        continue
                    print('Available candidates:')
                    for candidate in self.candidates.values():
                        print(f'{candidate.candidate_id}: {candidate.name}')
                    self.cast_vote(input('Voter ID: '), input('Candidate ID: '))
                    print('Vote cast successfully! New block added.')
                elif choice == '4':
                    self.blockchain.print_chain()
                elif choice == '5':
                    print('Blockchain is valid!' if self.blockchain.validate_chain() else 'Blockchain is invalid!')
                elif choice == '6':
                    print('Goodbye!')
                    break
                else:
                    print('Invalid choice. Enter 1 to 6.')
            except ValueError as error:
                print(f'Error: {error}')
            except (EOFError, KeyboardInterrupt):
                print('\nExiting.')
                break


if __name__ == '__main__':
    VotingSystem().run_menu()
