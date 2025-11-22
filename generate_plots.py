import os
import re
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def read_and_clean(csv_path):
    df = pd.read_csv(csv_path)
    # Extract numeric strength (mg) where possible
    if 'Strength' in df.columns:
        # Extract first number occurrence
        df['Strength_mg'] = df['Strength'].astype(str).str.extract(r"(\d+\.?\d*)")[0]
        df['Strength_mg'] = pd.to_numeric(df['Strength_mg'], errors='coerce')
    else:
        df['Strength_mg'] = pd.NA
    return df


def save_plot(fig, out_path):
    fig.savefig(out_path, bbox_inches='tight', dpi=150)
    plt.close(fig)


def plot_top_categories(df, out_dir):
    counts = df['Category'].value_counts().nlargest(10)
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.barplot(x=counts.values, y=counts.index, palette='Blues_r', ax=ax)
    ax.set_title('Top 10 Drug Categories')
    ax.set_xlabel('Count')
    ax.set_ylabel('Category')
    save_plot(fig, os.path.join(out_dir, 'top_categories.png'))


def plot_top_categories_presentation(df, out_dir, dpi=300):
    counts = df['Category'].value_counts().nlargest(10)
    fig, ax = plt.subplots(figsize=(10, 7))
    sns.barplot(x=counts.values, y=counts.index, palette='Blues_r', ax=ax)
    ax.set_title('Top Drug Categories')
    ax.set_xlabel('Count')
    ax.set_ylabel('Category')
    fig.savefig(os.path.join(out_dir, 'top_categories_presentation.png'), bbox_inches='tight', dpi=dpi)
    plt.close(fig)


def plot_classification_pie(df, out_dir):
    if 'Classification' in df.columns:
        counts = df['Classification'].value_counts()
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.pie(counts.values, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
        ax.set_title('Prescription vs Over-the-Counter')
        save_plot(fig, os.path.join(out_dir, 'classification_pie.png'))


def plot_classification_pie_presentation(df, out_dir, dpi=300):
    if 'Classification' in df.columns:
        counts = df['Classification'].value_counts()
        fig, ax = plt.subplots(figsize=(7, 7))
        ax.pie(counts.values, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
        ax.set_title('Prescription vs Over-the-Counter')
        fig.savefig(os.path.join(out_dir, 'classification_pie_presentation.png'), bbox_inches='tight', dpi=dpi)
        plt.close(fig)


def plot_strength_histogram(df, out_dir):
    if df['Strength_mg'].notna().any():
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.histplot(df['Strength_mg'].dropna(), bins=30, kde=False, color='#2b83ba', ax=ax)
        ax.set_title('Distribution of Strength (mg)')
        ax.set_xlabel('Strength (mg)')
        ax.set_ylabel('Count')
        save_plot(fig, os.path.join(out_dir, 'strength_histogram.png'))


def plot_strength_histogram_presentation(df, out_dir, dpi=300):
    if df['Strength_mg'].notna().any():
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.histplot(df['Strength_mg'].dropna(), bins=30, kde=False, color='#2b83ba', ax=ax)
        ax.set_title('Distribution of Strength (mg)')
        ax.set_xlabel('Strength (mg)')
        ax.set_ylabel('Count')
        fig.savefig(os.path.join(out_dir, 'strength_histogram_presentation.png'), bbox_inches='tight', dpi=dpi)
        plt.close(fig)


def plot_top_manufacturers(df, out_dir):
    if 'Manufacturer' in df.columns:
        counts = df['Manufacturer'].value_counts().nlargest(10)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.barplot(x=counts.values, y=counts.index, palette='Greens_r', ax=ax)
        ax.set_title('Top 10 Manufacturers')
        ax.set_xlabel('Count')
        ax.set_ylabel('Manufacturer')
        save_plot(fig, os.path.join(out_dir, 'top_manufacturers.png'))


def plot_dosage_form_counts(df, out_dir):
    if 'Dosage Form' in df.columns:
        counts = df['Dosage Form'].value_counts().nlargest(12)
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.barplot(x=counts.values, y=counts.index, palette='Oranges_r', ax=ax)
        ax.set_title('Most Common Dosage Forms')
        ax.set_xlabel('Count')
        ax.set_ylabel('Dosage Form')
        save_plot(fig, os.path.join(out_dir, 'dosage_forms.png'))


def main():
    base_dir = os.path.dirname(__file__)
    csv_path = os.path.join(base_dir, 'medicine_dataset.csv')
    out_dir = os.path.join(base_dir, 'static', 'plots')
    ensure_dir(out_dir)

    df = read_and_clean(csv_path)

    # Generate a compact set of presentation-ready plots (3 images)
    plot_top_categories_presentation(df, out_dir, dpi=300)
    plot_classification_pie_presentation(df, out_dir, dpi=300)
    plot_strength_histogram_presentation(df, out_dir, dpi=300)

    # Also keep the regular plots for quick viewing
    plot_top_categories(df, out_dir)
    plot_classification_pie(df, out_dir)
    plot_strength_histogram(df, out_dir)
    plot_top_manufacturers(df, out_dir)
    plot_dosage_form_counts(df, out_dir)

    # Write a small summary JSON with a few results for the presentation
    try:
        import json
        summary = {}
        summary['total_records'] = int(len(df))
        summary['top_categories'] = df['Category'].value_counts().nlargest(5).to_dict()
        if 'Manufacturer' in df.columns:
            summary['top_manufacturers'] = df['Manufacturer'].value_counts().nlargest(5).to_dict()
        if df['Strength_mg'].notna().any():
            s = df['Strength_mg'].dropna()
            summary['strength'] = {
                'count': int(s.count()),
                'mean_mg': float(round(s.mean(), 2)),
                'median_mg': float(round(s.median(), 2)),
                'min_mg': float(round(s.min(), 2)),
                'max_mg': float(round(s.max(), 2)),
            }
        with open(os.path.join(out_dir, 'plots_summary.json'), 'w') as fh:
            json.dump(summary, fh, indent=2)
    except Exception as exc:
        print('Could not write summary JSON:', exc)

    print('Presentation plots and summary saved to:', out_dir)


if __name__ == '__main__':
    main()
