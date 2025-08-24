import hashlib
import time
import json

class Block:
    def __init__(self, index, previous_hash, transactions):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = str(self.index) + str(self.timestamp) + str(self.transactions) + str(self.previous_hash)
        return hashlib.sha256(block_data.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.create_genesis_block()

    def create_genesis_block(self):
        """Create the first block (genesis block)."""
        genesis_block = Block(0, "0", [])
        self.chain.append(genesis_block)

    def get_latest_block(self):
        return self.chain[-1]

    def add_transaction(self, sender, recipient, amount):
        """Add a transaction to the list of pending transactions."""
        transaction = {
            'sender': sender,
            'recipient': recipient,
            'amount': amount
        }
        self.pending_transactions.append(transaction)

    def mine_block(self):
        """Mine a new block with the pending transactions."""
        latest_block = self.get_latest_block()
        new_block = Block(latest_block.index + 1, latest_block.hash, self.pending_transactions)
        self.chain.append(new_block)
        self.pending_transactions = []  # Clear the pending transactions

    def print_blockchain(self):
        """Print the blockchain in a human-readable way."""
        for block in self.chain:
            print(f"Block #{block.index} - Hash: {block.hash}")
            print(f"Transactions: {block.transactions}")
            print("-" * 40)

    def detect_transaction(self, sender=None, recipient=None):
        """Detect transactions involving a specific sender or recipient."""
        transactions = []
        for block in self.chain:
            for transaction in block.transactions:
                if (sender and transaction['sender'] == sender) or (recipient and transaction['recipient'] == recipient):
                    transactions.append(transaction)
        return transactions


# Initialize blockchain
blockchain = Blockchain()

# Add some transactions
blockchain.add_transaction("Alice", "Bob", 50)
blockchain.add_transaction("Bob", "Charlie", 30)

# Mine the block containing the transactions
blockchain.mine_block()

# Add more transactions
blockchain.add_transaction("Charlie", "Alice", 20)
blockchain.add_transaction("Alice", "Bob", 10)

# Mine another block
blockchain.mine_block()

# Print the entire blockchain
blockchain.print_blockchain()

# Detect transactions involving Alice
alice_transactions = blockchain.detect_transaction(sender="Alice")
print("\nTransactions involving Alice:")
print(alice_transactions)

# Detect transactions involving Bob
bob_transactions = blockchain.detect_transaction(recipient="Bob")
print("\nTransactions involving Bob:")
print(bob_transactions)
