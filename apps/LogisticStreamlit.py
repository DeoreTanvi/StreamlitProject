import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import streamlit as st
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score


def plot_decision_boundary(x_scaled, y_vals, scaler, model, title):
    """Build a matplotlib decision-boundary figure for 2D scaled features."""
    x_set = scaler.inverse_transform(x_scaled)
    x1, x2 = np.meshgrid(
        np.arange(start=x_set[:, 0].min() - 10, stop=x_set[:, 0].max() + 10, step=0.25),
        np.arange(start=x_set[:, 1].min() - 1000, stop=x_set[:, 1].max() + 1000, step=1000),
    )
    grid_preds = model.predict(scaler.transform(np.array([x1.ravel(), x2.ravel()]).T))

    fig, ax = plt.subplots()
    ax.contourf(x1, x2, grid_preds.reshape(x1.shape), alpha=0.75, cmap=ListedColormap(("red", "green")))
    ax.set_xlim(x1.min(), x1.max())
    ax.set_ylim(x2.min(), x2.max())

    colors = ("red", "green")
    for idx, label in enumerate(np.unique(y_vals)):
        ax.scatter(x_set[y_vals == label, 0], x_set[y_vals == label, 1], color=colors[idx], label=label)

    ax.set_title(title)
    ax.set_xlabel("Age")
    ax.set_ylabel("Estimated Salary")
    ax.legend()
    return fig


def load_dataset():
    """Load dataset from user upload or optional bundled sample CSV."""
    uploaded_file = st.file_uploader("Upload CSV file", type="csv")
    if uploaded_file is not None:
        return pd.read_csv(uploaded_file)

    default_csv = os.path.join(os.path.dirname(__file__), "Social_Network_Ads (1).csv")
    if os.path.exists(default_csv) and st.checkbox("Use Social_Network_Ads (1).csv"):
        return pd.read_csv(default_csv)
    return None


def main():
    st.title("Logistic Regression - Social Network Ads Prediction")
    st.header("Step 1: Load and Display Data")

    dataset = load_dataset()
    if dataset is None:
        st.info("Upload a CSV file or select the sample dataset above to continue.")
        return

    st.dataframe(dataset)

    st.header("Step 2: Train Logistic Regression Model")
    test_size = st.slider("Test Split Ratio", min_value=0.15, max_value=0.40, value=0.25, step=0.05)

    x = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=test_size, random_state=0)

    sc = StandardScaler()
    x_train = sc.fit_transform(x_train)
    x_test = sc.transform(x_test)

    classifier = LogisticRegression(random_state=0)
    classifier.fit(x_train, y_train)

    y_pred = classifier.predict(x_test)
    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    st.success(f"Model Trained Successfully! Accuracy Score: {acc:.4f} ({acc * 100:.2f}%)")
    st.subheader("Confusion Matrix")
    st.dataframe(pd.DataFrame(cm, index=["Actual 0", "Actual 1"], columns=["Pred 0", "Pred 1"]))

    st.header("Step 3: Predict for a New Customer")
    age = st.number_input("Age", min_value=18, max_value=100, value=30)
    salary = st.number_input("Estimated Salary", min_value=0, max_value=500000, value=87000, step=1000)
    if st.button("Predict"):
        scaled_input = sc.transform([[age, salary]])
        prediction = classifier.predict(scaled_input)[0]
        prob = classifier.predict_proba(scaled_input)[0][1]
        label = "Purchased (1)" if prediction == 1 else "Not Purchased (0)"
        st.write(f"**Prediction:** {label} (Purchase Probability: {prob:.2%})")

    st.header("Step 4: Decision Boundary Visualization")
    col1, col2 = st.columns(2)
    with col1:
        fig_train = plot_decision_boundary(x_train, y_train, sc, classifier, "Logistic Regression (Training set)")
        st.pyplot(fig_train)
        plt.close(fig_train)
    with col2:
        fig_test = plot_decision_boundary(x_test, y_test, sc, classifier, "Logistic Regression (Test set)")
        st.pyplot(fig_test)
        plt.close(fig_test)


if __name__ == "__main__":
    main()
