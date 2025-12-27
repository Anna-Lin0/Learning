import pandas as pd

def main():
    # ---------------- Loading Data ---------------
    # Load the dataset
    df = pd.read_csv('data.csv')

    # Display the first few rows
    print(df.head())

    # --------------- Summary ---------------------
    # Summary statistics
    print(df.describe())

    # --------------- Split --------------------

    # Define the split index
    split_index = int(len(df) * 0.8)  # 80% train, 20% test

    # Create the splits
    train_data = df.iloc[:split_index]
    test_data = df.iloc[split_index:]

    print(f"Train size: {len(train_data)}, Test size: {len(test_data)}")

    train_data.to_csv('train.csv',index=False)
    test_data.to_csv('test.csv',index=False)



if __name__ == "__main__":
    main()




