import unittest
from unittest.mock import patch
from main import VotingSystem


class VotingTests(unittest.TestCase):
    def setUp(self):
        self.system = VotingSystem()
        self.system.add_candidate('C001', 'Rahul')
        self.system.add_voter('V001', 'Raj')

    def test_genesis(self):
        self.assertTrue(self.system.blockchain.validate_chain())

    def test_duplicate_candidate(self):
        with self.assertRaises(ValueError):
            self.system.add_candidate('c001', 'Other')

    def test_duplicate_voter(self):
        with self.assertRaises(ValueError):
            self.system.add_voter('v001', 'Other')

    def test_vote(self):
        self.system.cast_vote('V001', 'C001')
        self.assertTrue(self.system.voters['V001'].has_voted)
        self.assertEqual(len(self.system.blockchain.chain), 2)
        self.assertTrue(self.system.blockchain.validate_chain())

    def test_double_vote(self):
        self.system.cast_vote('V001', 'C001')
        with self.assertRaises(ValueError):
            self.system.cast_vote('V001', 'C001')
        self.assertEqual(len(self.system.blockchain.chain), 2)

    def test_unknown_voter(self):
        with self.assertRaises(ValueError):
            self.system.cast_vote('V999', 'C001')

    def test_unknown_candidate(self):
        with self.assertRaises(ValueError):
            self.system.cast_vote('V001', 'C999')
        self.assertFalse(self.system.voters['V001'].has_voted)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            self.system.add_voter(' ', 'Raj')

    def test_tampering(self):
        self.system.cast_vote('V001', 'C001')
        self.system.blockchain.chain[1].transaction['candidate_id'] = 'C999'
        self.assertFalse(self.system.blockchain.validate_chain())

    def test_broken_link(self):
        self.system.cast_vote('V001', 'C001')
        block = self.system.blockchain.chain[1]
        block.previous_hash = 'wrong'
        block.hash = block.calculate_hash()
        self.assertFalse(self.system.blockchain.validate_chain())

    def test_menu_loop(self):
        with patch('builtins.input', side_effect=['9', '5', '6']), patch('builtins.print') as output:
            self.system.run_menu()
            output.assert_any_call('Invalid choice. Enter 1 to 6.')
            output.assert_any_call('Blockchain is valid!')
            output.assert_any_call('Goodbye!')


if __name__ == '__main__':
    unittest.main()
