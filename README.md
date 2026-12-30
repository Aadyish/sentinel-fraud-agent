# Sentinel: an AI agent for fraud investigation

**Status:** in progress. Data exploration is done; database design is next.

Sentinel will help a fraud analyst investigate suspicious card transactions by looking up real evidence in a database and writing a report. It supports the analyst and does not make the final decision.

## Data

I used the [simulated credit card transactions dataset](https://www.kaggle.com/datasets/kartik2112/fraud-detection) from Kaggle. The findings below come from the training file only, which has 1,296,675 transactions, 983 customers and 693 merchants.

## Findings

### 1. Fraud is rare
Only 0.58% of the transactions are fraud. This means accuracy is misleading: a model that always said "not fraud" would be 99.4% accurate but would catch no fraud at all.

### 2. Amount is a useful clue, but not enough on its own
The median fraud is $396.51, compared with $47.28 for a genuine transaction. I tested a simple rule that flags every transaction over $250:

- **Recall was 74.74%:** out of all the fraudulent transactions, 74.74% were over $250.
- **Precision was 14.59%:** out of all the transactions over $250, only 14.59% were fraud. The rest were genuine customers.

The very largest transactions are all genuine. The biggest fraud was $1,376.04, while the biggest genuine transaction was $28,948.90.

### 3. Fraud is much more common at night

| Time | Fraud rate |
|---|---|
| 10pm to midnight | about 2.9% |
| Midnight to 4am | about 1.5% |
| 4am to 10pm | about 0.1% |

### 4. Some categories are riskier than others
The three riskiest are online shopping (`shopping_net`, 1.76%), miscellaneous online (`misc_net`, 1.45%) and in-person groceries (`grocery_pos`, 1.41%).

### 5. Combining clues works better than using one

| Rule | Precision | Recall |
|---|---|---|
| Over $250 | 14.59% | 74.74% |
| Over $250, between 10pm and 4am | 36.80% | 63.44% |

Adding the time of day made the rule about 2.5 times more precise, but it caught fewer of the frauds.

### 6. Context matters more than any single transaction
I looked at one customer who had 10 fraudulent transactions within 31 hours. Nine were over $300, but one was only $17.17. We should not rely entirely on the amount, because a simple rule would miss that transaction. What makes it suspicious is the other frauds around it.

This is why I am building an agent that can look at a customer's wider history, instead of a fixed rule.

## Data issues

| Issue | What I will do |
|---|---|
| The data is simulated, so the patterns may not match real-world fraud | Make no claims about catching real fraud |
| Every merchant name starts with `fraud_`, including on genuine transactions, so it is not a clue | Remove the prefix before loading the data |
| `Unnamed: 0` is only a row number | Drop it and use `trans_num` to identify transactions |
| Dates are stored as text | Convert them to a proper date type |