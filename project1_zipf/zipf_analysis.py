"""
Project 1: Statistical Language Analysis - Zipf's Law
======================================================
This module performs comprehensive statistical analysis of language,
including Zipf's law verification, vocabulary coverage analysis,
and language core identification.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import pickle
import os
import re
from typing import Dict, List, Tuple, Optional
import networkx as nx


class ZipfAnalyzer:
    """
    Analyzer for Zipf's Law and statistical language properties.
    
    Zipf's Law states that the frequency of any word is inversely proportional
    to its rank in the frequency table. The product of rank × frequency ≈ constant.
    """
    
    def __init__(self, word_counts_path: Optional[str] = None):
        """
        Initialize the Zipf analyzer.
        
        Args:
            word_counts_path: Path to the word_counts.pkl file with preprocessed data
        """
        self.word_counts = None
        self.df_words = None
        self.core_edges = None
        self.zipf_constant = None
        
        if word_counts_path and os.path.exists(word_counts_path):
            self.load_data(word_counts_path)
    
    def load_data(self, path: str):
        """Load preprocessed word counts data from pickle file."""
        with open(path, 'rb') as f:
            data = pickle.load(f)
        
        self.word_counts = data
        if 'df' in data:
            self.df_words = data['df']
        if 'core_edges' in data:
            self.core_edges = data['core_edges']
        if 'zipf' in data:
            self.zipf_constant = data['zipf']
        if 'core_words' in data:
            self.core_words = data['core_words']
            
        print(f"Loaded data with keys: {list(data.keys())}")
        return data
    
    def calculate_zipf_statistics(self, word_freq: Dict[str, int]) -> pd.DataFrame:
        """
        Calculate Zipf statistics from word frequency data.
        
        Args:
            word_freq: Dictionary mapping words to their frequencies
            
        Returns:
            DataFrame with rank, frequency, and Zipf's law analysis
        """
        # Sort by frequency descending
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        
        data = []
        for rank, (word, freq) in enumerate(sorted_words, 1):
            zipf_product = rank * freq
            log_rank = np.log10(rank)
            log_freq = np.log10(freq) if freq > 0 else 0
            
            data.append({
                'word': word,
                'rank': rank,
                'frequency': freq,
                'zipf_product': zipf_product,
                'log_rank': log_rank,
                'log_freq': log_freq
            })
        
        df = pd.DataFrame(data)
        
        # Calculate average Zipf constant (excluding outliers at extremes)
        if len(df) > 20:
            middle_section = df[(df['rank'] >= 10) & (df['rank'] <= len(df) * 0.8)]
            self.zipf_constant = middle_section['zipf_product'].mean()
        else:
            self.zipf_constant = df['zipf_product'].mean()
            
        return df
    
    def verify_zipf_law(self) -> Dict:
        """
        Verify if Zipf's law holds for the loaded corpus.
        
        Returns:
            Dictionary with verification results and statistics
        """
        if self.df_words is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        df = self.df_words.copy()
        
        # Ensure we have required columns
        if 'rank' not in df.columns or 'count' not in df.columns:
            if 'rank' not in df.columns and 'word' in df.columns:
                df = df.sort_values('count', ascending=False).reset_index(drop=True)
                df['rank'] = range(1, len(df) + 1)
        
        # Calculate Zipf products
        df['zipf_product'] = df['rank'] * df['count']
        
        # Calculate log values for linear regression
        df['log_rank'] = np.log10(df['rank'])
        df['log_freq'] = np.log10(df['count'].replace(0, 1))
        
        # Linear regression on log-log scale (Zipf's law predicts slope ≈ -1)
        slope, intercept = np.polyfit(df['log_rank'], df['log_freq'], 1)
        
        # Calculate R-squared
        y_pred = slope * df['log_rank'] + intercept
        ss_res = np.sum((df['log_freq'] - y_pred) ** 2)
        ss_tot = np.sum((df['log_freq'] - df['log_freq'].mean()) ** 2)
        r_squared = 1 - (ss_res / ss_tot)
        
        # Zipf's law verification: slope should be close to -1
        zipf_verified = abs(slope + 1) < 0.3  # Allow 30% deviation
        
        results = {
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_squared,
            'zipf_verified': zipf_verified,
            'avg_zipf_constant': df['zipf_product'].median(),
            'total_words': len(df),
            'total_tokens': df['count'].sum()
        }
        
        return results
    
    def find_vocabulary_for_coverage(self, target_coverage: float = 0.90) -> pd.DataFrame:
        """
        Find the minimum vocabulary needed to understand a given percentage of text.
        
        Args:
            target_coverage: Target coverage (e.g., 0.90 for 90%)
            
        Returns:
            DataFrame with words needed for target coverage
        """
        if self.df_words is None:
            raise ValueError("No data loaded. Call load_data() first.")
        
        df = self.df_words.copy()
        
        # Sort by count (descending)
        if 'rank' in df.columns:
            df = df.sort_values('rank')
        else:
            df = df.sort_values('count', ascending=False)
        
        total_tokens = df['count'].sum()
        target_tokens = total_tokens * target_coverage
        
        cumulative = 0
        words_needed = []
        
        for idx, row in df.iterrows():
            cumulative += row['count']
            words_needed.append({
                'word': row['word'],
                'count': row['count'],
                'cumulative_coverage': cumulative / total_tokens
            })
            
            if cumulative >= target_tokens:
                break
        
        result_df = pd.DataFrame(words_needed)
        
        print(f"\n{'='*60}")
        print(f"VOCABULARY COVERAGE ANALYSIS")
        print(f"{'='*60}")
        print(f"Target coverage: {target_coverage*100:.1f}%")
        print(f"Words needed: {len(result_df)}")
        print(f"Total unique words in corpus: {len(df)}")
        print(f"Percentage of vocabulary needed: {len(result_df)/len(df)*100:.2f}%")
        print(f"{'='*60}")
        
        return result_df
    
    def identify_language_core(self, top_n: int = 50) -> Tuple[nx.Graph, pd.DataFrame]:
        """
        Identify the core of the language based on word connections.
        
        The language core consists of highly connected function words
        (prepositions, pronouns, particles, etc.) that appear frequently
        and connect with many other words.
        
        Args:
            top_n: Number of top words to analyze
            
        Returns:
            Tuple of (NetworkX graph, DataFrame with core words statistics)
        """
        if self.core_edges is None or self.df_words is None:
            raise ValueError("No edge data loaded. Call load_data() first.")
        
        df = self.df_words.copy()
        
        # Get top N words by rank/count
        if 'rank' in df.columns:
            top_words = set(df.nsmallest(top_n, 'rank')['word'])
        else:
            top_words = set(df.nlargest(top_n, 'count')['word'])
        
        # First pass: count GLOBAL degree (connections to ALL words, not just top_n)
        global_degree = {word: 0 for word in top_words}
        global_weighted_degree = {word: 0 for word in top_words}
        
        for edge in self.core_edges:
            if len(edge) >= 2:
                u, v = edge[0], edge[1]
                weight = edge[2] if len(edge) > 2 else 1
                
                # Count connection even if the other word is not in top_n
                if u in top_words:
                    global_degree[u] += 1
                    global_weighted_degree[u] += weight
                if v in top_words:
                    global_degree[v] += 1
                    global_weighted_degree[v] += weight
        
        # Build graph with filtered edges (only between top_n words for visualization)
        G = nx.Graph()
        
        for edge in self.core_edges:
            if len(edge) >= 2:
                u, v = edge[0], edge[1]
                weight = edge[2] if len(edge) > 2 else 1
                
                if u in top_words and v in top_words:
                    if G.has_edge(u, v):
                        G[u][v]['weight'] += weight
                    else:
                        G.add_edge(u, v, weight=weight)
        
        # Store global degrees on graph nodes for plotting
        for word in G.nodes():
            G.nodes[word]['global_degree'] = global_degree.get(word, 0)
            G.nodes[word]['global_weighted_degree'] = global_weighted_degree.get(word, 0)
        
        # Calculate node statistics
        core_stats = []
        for word in top_words:
            if word in G.nodes():
                local_degree = G.degree(word)
                weighted_degree = sum(G[word][neighbor]['weight'] for neighbor in G.neighbors(word))
            else:
                local_degree = 0
                weighted_degree = 0
            
            freq = df[df['word'] == word]['count'].values
            freq = freq[0] if len(freq) > 0 else 0
            
            core_stats.append({
                'word': word,
                'count': freq,
                'local_degree': local_degree,
                'global_degree': global_degree.get(word, 0),
                'weighted_degree': weighted_degree,
                'global_weighted_degree': global_weighted_degree.get(word, 0),
                'is_core': global_degree.get(word, 0) > np.mean(list(global_degree.values())) if global_degree else False
            })
        
        core_df = pd.DataFrame(core_stats).sort_values('global_weighted_degree', ascending=False)
        
        return G, core_df
    
    def classify_word_types(self) -> Dict[str, List[str]]:
        """
        Classify words into categories based on their position in the ranking.
        
        Returns:
            Dictionary with word categories:
            - function_words: Top-ranked words (prepositions, pronouns, etc.)
            - content_words: Middle-ranked words (nouns, verbs with meaning)
            - rare_words: Bottom-ranked words (specialized vocabulary)
        """
        if self.df_words is None:
            raise ValueError("No data loaded.")
        
        df = self.df_words.copy()
        total = len(df)
        
        # Define thresholds
        top_threshold = int(total * 0.05)  # Top 5%
        bottom_threshold = int(total * 0.80)  # Bottom 20%
        
        if 'rank' in df.columns:
            df = df.sort_values('rank')
        else:
            df = df.sort_values('count', ascending=False).reset_index(drop=True)
            df['rank'] = range(1, len(df) + 1)
        
        categories = {
            'function_words': df[df['rank'] <= top_threshold]['word'].tolist(),
            'content_words': df[(df['rank'] > top_threshold) & (df['rank'] <= bottom_threshold)]['word'].tolist(),
            'rare_words': df[df['rank'] > bottom_threshold]['word'].tolist()
        }
        
        return categories
    
    def plot_zipf_distribution(self, save_path: Optional[str] = None):
        """Plot Zipf's law distribution with log-log scale."""
        if self.df_words is None:
            raise ValueError("No data loaded.")
        
        df = self.df_words.copy()
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Plot 1: Log-log count vs rank
        ax1 = axes[0]
        if 'rank' not in df.columns:
            df = df.sort_values('count', ascending=False).reset_index(drop=True)
            df['rank'] = range(1, len(df) + 1)
        
        ax1.loglog(df['rank'], df['count'], 'b.', alpha=0.5, markersize=3)
        
        # Add theoretical Zipf line
        ranks = np.array(df['rank'])
        theoretical = df['count'].max() / ranks
        ax1.loglog(ranks, theoretical, 'r-', linewidth=2, label="Theoretical Zipf (slope=-1)")
        
        ax1.set_xlabel('Rank (log scale)', fontsize=12)
        ax1.set_ylabel('Frequency (log scale)', fontsize=12)
        ax1.set_title("Zipf's Law Verification", fontsize=14, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Zipf product (should be approximately constant)
        ax2 = axes[1]
        df['zipf_product'] = df['rank'] * df['count']
        ax2.plot(df['rank'], df['zipf_product'], 'g.', alpha=0.5, markersize=3)
        ax2.axhline(y=df['zipf_product'].median(), color='r', linestyle='--', 
                   label=f'Median: {df["zipf_product"].median():.0f}')
        
        ax2.set_xlabel('Rank', fontsize=12)
        ax2.set_ylabel('Rank × Frequency', fontsize=12)
        ax2.set_title("Zipf's Constant (Rank × Frequency)", fontsize=14, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"Saved plot to {save_path}")
        
        plt.show()
    
    def plot_vocabulary_coverage(self, save_path: Optional[str] = None):
        """Plot cumulative vocabulary coverage curve."""
        if self.df_words is None:
            raise ValueError("No data loaded.")
        
        df = self.df_words.copy()
        
        if 'rank' not in df.columns:
            df = df.sort_values('count', ascending=False).reset_index(drop=True)
            df['rank'] = range(1, len(df) + 1)
        else:
            df = df.sort_values('rank')
        
        total_tokens = df['count'].sum()
        df['cumulative'] = df['count'].cumsum() / total_tokens
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(df['rank'], df['cumulative'] * 100, 'b-', linewidth=2)
        
        # Mark 50%, 90%, 95% thresholds
        thresholds = [0.50, 0.90, 0.95]
        colors = ['green', 'orange', 'red']
        
        for thresh, color in zip(thresholds, colors):
            words_needed = df[df['cumulative'] >= thresh]['rank'].min()
            ax.axhline(y=thresh*100, color=color, linestyle='--', alpha=0.7)
            ax.axvline(x=words_needed, color=color, linestyle='--', alpha=0.7)
            ax.annotate(f'{int(thresh*100)}%: {words_needed} words', 
                       xy=(words_needed, thresh*100), 
                       xytext=(words_needed + len(df)*0.05, thresh*100 - 3),
                       fontsize=10, color=color)
        
        ax.set_xlabel('Number of Words Known', fontsize=12)
        ax.set_ylabel('Text Coverage (%)', fontsize=12)
        ax.set_title('Vocabulary Size vs Text Understanding', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0, len(df))
        ax.set_ylim(0, 105)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            
        plt.show()
    
    def plot_language_core(self, top_n: int = 50, save_path: Optional[str] = None):
        """Visualize the language core as a network graph."""
        G, core_df = self.identify_language_core(top_n)
        
        if len(G.nodes()) == 0:
            print("No nodes in graph. Check your data.")
            return
        
        fig, ax = plt.subplots(figsize=(18, 15))
        
        # Node sizes based on GLOBAL degree (connections to ALL words, not just shown ones)
        global_degrees = {node: G.nodes[node].get('global_degree', 1) for node in G.nodes()}
        max_global_degree = max(global_degrees.values()) if global_degrees else 1
        node_sizes = [200 + (global_degrees.get(node, 0) / max_global_degree) * 2500 for node in G.nodes()]
        
        # Color by word frequency/count (heatmap style)
        word_counts = {}
        for node in G.nodes():
            row = core_df[core_df['word'] == node]
            word_counts[node] = row['count'].values[0] if len(row) > 0 else 0
        node_colors = [word_counts.get(node, 0) for node in G.nodes()]
        
        # Layout
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        
        # Draw
        nodes = nx.draw_networkx_nodes(G, pos, node_size=node_sizes, 
                                       node_color=node_colors, cmap=plt.cm.YlOrRd, alpha=0.9)
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
        
        # Edge weights
        edges = G.edges(data=True)
        if edges:
            weights = [data.get('weight', 1) for u, v, data in edges]
            max_w = max(weights) if weights else 1
            widths = [0.5 + (w / max_w) * 3 for w in weights]
            nx.draw_networkx_edges(G, pos, width=widths, alpha=0.3, edge_color='gray')
        
        cbar = plt.colorbar(nodes, label='Częstość słowa (count)')
        plt.title(f'Jądro języka - Sieć słów (Top {top_n})\nWielkość = globalna liczba połączeń, Kolor = częstość', 
                  fontsize=14, fontweight='bold')
        plt.axis('off')
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
        
        plt.show()
    
    def generate_report(self) -> str:
        """Generate a comprehensive analysis report."""
        if self.df_words is None:
            return "No data loaded. Cannot generate report."
        
        report = []
        report.append("=" * 70)
        report.append("ZIPF'S LAW STATISTICAL LANGUAGE ANALYSIS REPORT")
        report.append("=" * 70)
        
        # Basic statistics
        df = self.df_words
        report.append(f"\nCORPUS STATISTICS:")
        report.append(f"   Total unique words: {len(df):,}")
        report.append(f"   Total tokens: {df['count'].sum():,}")
        report.append(f"   Average word count: {df['count'].mean():.2f}")
        
        # Zipf verification
        try:
            zipf_results = self.verify_zipf_law()
            report.append(f"\nZIPF'S LAW VERIFICATION:")
            report.append(f"   Slope (should be -1): {zipf_results['slope']:.4f}")
            report.append(f"   R-squared: {zipf_results['r_squared']:.4f}")
            report.append(f"   Zipf's law holds: {'YES' if zipf_results['zipf_verified'] else 'NO'}")
            report.append(f"   Median Zipf constant (rank x freq): {zipf_results['avg_zipf_constant']:.0f}")
        except Exception as e:
            report.append(f"\nCould not verify Zipf's law: {e}")
        
        # Vocabulary coverage
        report.append(f"\nVOCABULARY COVERAGE:")
        for coverage in [0.50, 0.75, 0.90, 0.95]:
            try:
                coverage_df = self.find_vocabulary_for_coverage(coverage)
                report.append(f"   {int(coverage*100)}% coverage: {len(coverage_df):,} words needed")
            except Exception:
                pass
        
        # Word categories
        try:
            categories = self.classify_word_types()
            report.append(f"\nWORD CLASSIFICATION:")
            report.append(f"   Function words (top 5%): {len(categories['function_words']):,}")
            report.append(f"   Content words (5-80%): {len(categories['content_words']):,}")
            report.append(f"   Rare words (bottom 20%): {len(categories['rare_words']):,}")
            
            # Show top function words
            report.append(f"\n   Top 20 function words:")
            report.append(f"   {', '.join(categories['function_words'][:20])}")
        except Exception:
            pass
        
        report.append("\n" + "=" * 70)
        
        return "\n".join(report)


def main():
    """Main function to run the Zipf analysis."""
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Try to find word_counts.pkl (relative to script location)
    possible_paths = [
        os.path.join(script_dir, "..", "word_counts.pkl"),  # nlp_projects_all/word_counts.pkl
        os.path.join(script_dir, "..", "..", "word_counts.pkl"),  # parent of nlp_projects_all
        os.path.join(script_dir, "word_counts.pkl"),  # same directory as script
    ]
    
    data_path = None
    for path in possible_paths:
        if os.path.exists(path):
            data_path = path
            break
    
    if data_path is None:
        print("Could not find word_counts.pkl file!")
        print("Please provide the path to the file.")
        return
    
    print(f"Loading data from: {data_path}")
    
    # Create analyzer and run analysis
    analyzer = ZipfAnalyzer(data_path)
    
    # Generate and print report
    report = analyzer.generate_report()
    print(report)
    
    # Generate visualizations
    print("\nGenerating visualizations...")
    
    try:
        analyzer.plot_zipf_distribution(save_path="zipf_distribution.png")
    except Exception as e:
        print(f"Could not generate Zipf distribution plot: {e}")
    
    try:
        analyzer.plot_vocabulary_coverage(save_path="vocabulary_coverage.png")
    except Exception as e:
        print(f"Could not generate vocabulary coverage plot: {e}")
    
    try:
        analyzer.plot_language_core(top_n=50, save_path="language_core.png")
    except Exception as e:
        print(f"Could not generate language core plot: {e}")
    
    # Save 90% coverage word list
    try:
        coverage_df = analyzer.find_vocabulary_for_coverage(0.90)
        coverage_df.to_csv("words_for_90_percent_coverage.csv", index=False)
        print("\nSaved word list for 90% coverage to 'words_for_90_percent_coverage.csv'")
    except Exception as e:
        print(f"Could not save coverage word list: {e}")


if __name__ == "__main__":
    main()
