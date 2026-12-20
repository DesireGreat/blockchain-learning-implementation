# =========================================================
# IMPLEMENTATION OF BLOCKCHAIN USING PYTHON
# =========================================================

# ---------------------------------------------------------
# STEP 1: IMPORT REQUIRED LIBRARIES
# ---------------------------------------------------------

# hashlib is used to generate cryptographic hashes.
import hashlib

# json is used for handling structured data.
import json

# datetime is used to record the date and time
# when a block is created.
from datetime import datetime


# ---------------------------------------------------------
# STEP 2: CREATE THE BLOCK CLASS
# ---------------------------------------------------------

class Block:

    # Constructor for creating a new block.
    def __init__(self, index, transactions, previous_hash):

        # Store the position/number of the block.
        self.index = index

        # Store transaction or other data.
        self.transactions = transactions

        # Store the current date and time.
        self.timestamp = str(datetime.now())

        # Store the hash of the previous block.
        self.previous_hash = previous_hash

        # Nonce is initially set to zero.
        # It will be changed during mining.
        self.nonce = 0

        # Calculate the initial hash of the block.
        self.hash = self.calculate_hash()


    # -----------------------------------------------------
    # STEP 3: CALCULATE SHA-256 HASH
    # -----------------------------------------------------

    def calculate_hash(self):

        # Combine all important block information
        # into one string.
        block_data = (
            str(self.index)
            + str(self.transactions)
            + str(self.timestamp)
            + str(self.previous_hash)
            + str(self.nonce)
        )

        # Convert the block data into bytes.
        block_bytes = block_data.encode()

        # Generate SHA-256 hash.
        hash_result = hashlib.sha256(block_bytes).hexdigest()

        # Return the generated hash.
        return hash_result


    # -----------------------------------------------------
    # STEP 4: MINE THE BLOCK
    # -----------------------------------------------------

    def mine_block(self, difficulty):

        # Create the target prefix.
        # If difficulty = 4, target becomes "0000".
        target = "0" * difficulty

        # Continue changing nonce until the hash
        # starts with the required number of zeros.
        while self.hash[:difficulty] != target:

            # Increase nonce by one.
            self.nonce += 1

            # Calculate a new hash.
            self.hash = self.calculate_hash()

        # Display successful mining information.
        print("Block mined!")
        print("Hash:", self.hash)
        print("Nonce:", self.nonce)


# ---------------------------------------------------------
# STEP 5: CREATE THE BLOCKCHAIN CLASS
# ---------------------------------------------------------

class Blockchain:

    # Constructor for creating a blockchain.
    def __init__(self):

        # Create an empty list to store blocks.
        self.chain = []

        # Set mining difficulty.
        # Difficulty 4 means the hash must begin with 0000.
        self.difficulty = 4

        # Create the first block.
        self.create_genesis_block()


    # -----------------------------------------------------
    # STEP 6: CREATE GENESIS BLOCK
    # -----------------------------------------------------

    def create_genesis_block(self):

        # Create the first block of the blockchain.
        genesis_block = Block(
            0,
            "Genesis Block",
            "0"
        )

        # Add Genesis Block to the blockchain.
        self.chain.append(genesis_block)


    # -----------------------------------------------------
    # STEP 7: GET THE LATEST BLOCK
    # -----------------------------------------------------

    def get_latest_block(self):

        # Return the last block in the chain.
        return self.chain[-1]


    # -----------------------------------------------------
    # STEP 8: ADD A NEW BLOCK
    # -----------------------------------------------------

    def add_block(self, transactions):

        # Get the previous/latest block.
        previous_block = self.get_latest_block()

        # Create a new block.
        new_block = Block(
            len(self.chain),
            transactions,
            previous_block.hash
        )

        # Mine the newly created block.
        new_block.mine_block(self.difficulty)

        # Add the mined block to the blockchain.
        self.chain.append(new_block)


    # -----------------------------------------------------
    # STEP 9: VALIDATE THE BLOCKCHAIN
    # -----------------------------------------------------

    def is_chain_valid(self):

        # Start checking from Block 1 because
        # Block 0 is the Genesis Block.
        for i in range(1, len(self.chain)):

            # Get the current block.
            current_block = self.chain[i]

            # Get the previous block.
            previous_block = self.chain[i - 1]


            # -------------------------------------------------
            # CHECK 1: VERIFY CURRENT BLOCK HASH
            # -------------------------------------------------

            # Recalculate the current block's hash
            # and compare it with the stored hash.
            if current_block.hash != current_block.calculate_hash():

                # The block has been modified.
                return False


            # -------------------------------------------------
            # CHECK 2: VERIFY PREVIOUS HASH CONNECTION
            # -------------------------------------------------

            # Check whether the current block is correctly
            # connected to the previous block.
            if current_block.previous_hash != previous_block.hash:

                # The blockchain connection is broken.
                return False


        # If all blocks pass the checks,
        # the blockchain is valid.
        return True


# =========================================================
# STEP 10: CREATE THE BLOCKCHAIN
# =========================================================

# Create a blockchain object.
my_blockchain = Blockchain()


# =========================================================
# STEP 11: ADD FIRST TRANSACTION
# =========================================================

print("\nMining Block 1...")

# Add Alice's transaction.
my_blockchain.add_block(
    {
        "sender": "Alice",
        "receiver": "Bob",
        "amount": 50
    }
)


# =========================================================
# STEP 12: ADD SECOND TRANSACTION
# =========================================================

print("\nMining Block 2...")

# Add Bob's transaction.
my_blockchain.add_block(
    {
        "sender": "Bob",
        "receiver": "Charlie",
        "amount": 25
    }
)


# =========================================================
# STEP 13: DISPLAY THE COMPLETE BLOCKCHAIN
# =========================================================

print("\n================ BLOCKCHAIN ================\n")

# Visit every block in the blockchain.
for block in my_blockchain.chain:

    # Display block number.
    print("Block:", block.index)

    # Display transaction information.
    print("Transactions:", block.transactions)

    # Display block creation time.
    print("Timestamp:", block.timestamp)

    # Display previous block hash.
    print("Previous Hash:", block.previous_hash)

    # Display current block hash.
    print("Hash:", block.hash)

    # Display nonce used for mining.
    print("Nonce:", block.nonce)

    # Print separator.
    print("--------------------------------------------")


# =========================================================
# STEP 14: VALIDATE THE BLOCKCHAIN
# =========================================================

print("\nIs blockchain valid?")

# Check whether the blockchain is valid.
print(my_blockchain.is_chain_valid())