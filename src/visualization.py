"""Plotting functions used in the Task 2 EDA notebook."""

from typing import Optional

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_indicator_trend(
    history: pd.DataFrame,
    title: str,
    ylabel: str,
    events: Optional[pd.DataFrame] = None,
    save_path: Optional[str] = None,
):
    """Plot an indicator's value over time, optionally with event markers overlaid."""
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(history["observation_date"], history["value_numeric"], marker="o", color="steelblue")

    if events is not None:
        for _, event in events.iterrows():
            ax.axvline(event["observation_date"], color="gray", linestyle="--", alpha=0.5)
            ax.text(
                event["observation_date"], ax.get_ylim()[1] * 0.95,
                event["indicator"], rotation=90, fontsize=7, va="top",
            )

    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel(ylabel)
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_bar_counts(counts: pd.Series, title: str, xlabel: str, save_path: Optional[str] = None):
    """Plot a simple bar chart from a value_counts style series."""
    fig, ax = plt.subplots(figsize=(7, 4))
    counts.plot(kind="bar", ax=ax, color="steelblue")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Count")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_correlation_heatmap(corr_matrix: pd.DataFrame, title: str, save_path: Optional[str] = None):
    """Plot a correlation heatmap for a set of indicators."""
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", center=0, fmt=".2f", ax=ax)
    ax.set_title(title)
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig


def plot_gender_comparison(male_value: float, female_value: float, title: str, save_path: Optional[str] = None):
    """Plot a simple bar comparison of a male vs female value."""
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar(["Male", "Female"], [male_value, female_value], color=["steelblue", "salmon"])
    ax.set_title(title)
    ax.set_ylabel("Percentage")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150)
    return fig
