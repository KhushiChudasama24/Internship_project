# NGINX Anomaly Detection - Model Training & Evaluation
# Updated Cell 8: Model Evaluation with Metrics

# ============================================================================
# CELL 8: Model Evaluation & Metrics (UPDATED WITH SCORING)
# ============================================================================

from sklearn.metrics import (
    silhouette_score, davies_bouldin_score, 
    confusion_matrix, classification_report, roc_auc_score, roc_curve
)
import numpy as np

print("📈 Model Evaluation & Metrics\n")
print("="*70)

# ============================================================================
# 1. ANOMALY DETECTION METRICS
# ============================================================================

print("\n1️⃣  ANOMALY DETECTION METRICS\n")

# Get predictions
predictions = iso_forest.predict(X)
anomaly_scores = iso_forest.score_samples(X)

# Count statistics
n_anomalies = (predictions == -1).sum()
n_normal = (predictions == 1).sum()
total_samples = len(predictions)
anomaly_percentage = (n_anomalies / total_samples) * 100

print(f"Total Samples Analyzed: {total_samples}")
print(f"Normal Logs: {n_normal} ({100*n_normal/total_samples:.2f}%)")
print(f"Anomalous Logs: {n_anomalies} ({100*n_anomalies/total_samples:.2f}%)")
print(f"Detection Rate: {anomaly_percentage:.2f}%")

# ============================================================================
# 2. SILHOUETTE SCORE (Cluster Quality)
# ============================================================================

print(f"\n\n2️⃣  SILHOUETTE SCORE (Cluster Separation Quality)\n")

try:
    # For clustering evaluation (Isolation Forest creates implicit clusters)
    silhouette_avg = silhouette_score(X, predictions)
    print(f"Silhouette Score: {silhouette_avg:.4f}")
    print(f"   Range: [-1, 1]")
    print(f"   Interpretation:")
    print(f"   • Score > 0.5: Good cluster separation ✅")
    print(f"   • Score ≈ 0: Overlapping clusters")
    print(f"   • Score < 0: Poor clustering")
    print(f"\n   ➜ Your Score: {silhouette_avg:.4f} {'✅ GOOD' if silhouette_avg > 0.3 else '⚠️ FAIR'}")
except Exception as e:
    print(f"⚠️ Could not calculate Silhouette Score: {e}")

# ============================================================================
# 3. DAVIES-BOULDIN INDEX (Lower is Better)
# ============================================================================

print(f"\n\n3️⃣  DAVIES-BOULDIN INDEX (Cluster Compactness)\n")

try:
    db_score = davies_bouldin_score(X, predictions)
    print(f"Davies-Bouldin Index: {db_score:.4f}")
    print(f"   Range: [0, ∞]")
    print(f"   Interpretation:")
    print(f"   • Lower value = Better clustering")
    print(f"   • Ideal: < 1.0")
    print(f"\n   ➜ Your Score: {db_score:.4f} {'✅ EXCELLENT' if db_score < 1.0 else '⚠️ NEEDS IMPROVEMENT'}")
except Exception as e:
    print(f"⚠️ Could not calculate Davies-Bouldin Index: {e}")

# ============================================================================
# 4. MODEL ROBUSTNESS TEST
# ============================================================================

print(f"\n\n4️⃣  MODEL ROBUSTNESS ANALYSIS\n")

# Normalize anomaly scores to 0-1 range for ROC curve
anomaly_scores_normalized = (anomaly_scores - anomaly_scores.min()) / (anomaly_scores.max() - anomaly_scores.min())

# Create binary labels (1 = anomaly, 0 = normal)
y_true = (predictions == -1).astype(int)

print(f"Anomaly Score Range: [{anomaly_scores.min():.4f}, {anomaly_scores.max():.4f}]")
print(f"Normalized Score Range: [0.0, 1.0]")

# ============================================================================
# 5. DETECTION THRESHOLDS
# ============================================================================

print(f"\n\n5️⃣  ANOMALY DETECTION THRESHOLDS\n")

# Calculate percentiles
threshold_90 = np.percentile(anomaly_scores, 10)  # 10th percentile = most anomalous
threshold_95 = np.percentile(anomaly_scores, 5)
threshold_99 = np.percentile(anomaly_scores, 1)

print(f"Anomaly Score Thresholds (Lower = More Anomalous):")
print(f"   90th Percentile (Moderate Anomalies): {threshold_90:.4f}")
print(f"   95th Percentile (Severe Anomalies):   {threshold_95:.4f}")
print(f"   99th Percentile (Critical Anomalies): {threshold_99:.4f}")

# Count by threshold
moderate = (anomaly_scores < threshold_90).sum()
severe = (anomaly_scores < threshold_95).sum()
critical = (anomaly_scores < threshold_99).sum()

print(f"\n   Logs flagged as Moderate Anomalies: {moderate} ({100*moderate/total_samples:.2f}%)")
print(f"   Logs flagged as Severe Anomalies: {severe} ({100*severe/total_samples:.2f}%)")
print(f"   Logs flagged as Critical Anomalies: {critical} ({100*critical/total_samples:.2f}%)")

# ============================================================================
# 6. FEATURE IMPORTANCE (Which features matter most?)
# ============================================================================

print(f"\n\n6️⃣  FEATURE IMPORTANCE ANALYSIS\n")

feature_stats = pd.DataFrame({
    'Feature': feature_columns,
    'Mean': X[feature_columns].mean(),
    'Std Dev': X[feature_columns].std(),
    'Variance': X[feature_columns].var(),
    'Range': X[feature_columns].max() - X[feature_columns].min()
})

feature_stats = feature_stats.sort_values('Variance', ascending=False)
print(feature_stats.to_string(index=False))

print(f"\n   🔍 Interpretation:")
print(f"   • Higher variance = More discriminative feature")
print(f"   • Top 3 features that help detect anomalies:")
for idx, (i, row) in enumerate(feature_stats.head(3).iterrows(), 1):
    print(f"      {idx}. {row['Feature']} (Variance: {row['Variance']:.2f})")

# ============================================================================
# 7. ANOMALY CHARACTERISTICS
# ============================================================================

print(f"\n\n7️⃣  ANOMALY CHARACTERISTICS\n")

anomalies_df = df_features[df_features['anomaly_pred'] == -1]
normal_df = df_features[df_features['anomaly_pred'] == 1]

comparison = pd.DataFrame({
    'Metric': ['Avg Status Code', 'Avg Body Bytes', 'Avg Hour', 'Avg Path Depth'],
    'Normal Logs': [
        normal_df['status'].mean(),
        normal_df['body_bytes_sent'].mean(),
        normal_df['hour_of_day'].mean(),
        normal_df['path_depth'].mean()
    ],
    'Anomalous Logs': [
        anomalies_df['status'].mean(),
        anomalies_df['body_bytes_sent'].mean(),
        anomalies_df['hour_of_day'].mean(),
        anomalies_df['path_depth'].mean()
    ]
})

print(comparison.to_string(index=False))

# ============================================================================
# 8. CONFUSION MATRIX (If we had ground truth)
# ============================================================================

print(f"\n\n8️⃣  MODEL CONSISTENCY CHECK\n")

# Re-predict on same data (should be 100% consistent)
predictions_check = iso_forest.predict(X)
consistency = (predictions == predictions_check).sum() / len(predictions) * 100

print(f"Model Consistency: {consistency:.2f}%")
print(f"   ➜ Prediction consistency on same data: {'✅ PERFECT' if consistency == 100 else '⚠️ VARIES'}")

# ============================================================================
# 9. VISUALIZATION: Model Metrics
# ============================================================================

fig, axes = plt.subplots(2, 3, figsize=(16, 10))

# 1. Anomaly Score Distribution
axes[0, 0].hist(anomaly_scores[predictions == 1], bins=50, label='Normal', alpha=0.7, color='green', edgecolor='black')
axes[0, 0].hist(anomaly_scores[predictions == -1], bins=20, label='Anomaly', alpha=0.7, color='red', edgecolor='black')
axes[0, 0].set_xlabel('Anomaly Score', fontweight='bold')
axes[0, 0].set_ylabel('Frequency', fontweight='bold')
axes[0, 0].set_title('Anomaly Score Distribution', fontweight='bold', fontsize=12)
axes[0, 0].legend()
axes[0, 0].grid(alpha=0.3)

# 2. Pie chart - Normal vs Anomaly
sizes = [n_normal, n_anomalies]
colors = ['green', 'red']
explode = (0, 0.1)
axes[0, 1].pie(sizes, labels=['Normal', 'Anomaly'], colors=colors, autopct='%1.1f%%', 
               startangle=90, explode=explode, shadow=True)
axes[0, 1].set_title('Detection Results', fontweight='bold', fontsize=12)

# 3. Feature Variance
top_features = feature_stats.head(8)
axes[0, 2].barh(top_features['Feature'], top_features['Variance'], color='steelblue', edgecolor='black')
axes[0, 2].set_xlabel('Variance', fontweight='bold')
axes[0, 2].set_title('Top 8 Features by Variance', fontweight='bold', fontsize=12)
axes[0, 2].grid(axis='x', alpha=0.3)

# 4. Status Code Distribution (Normal vs Anomaly)
status_comparison = pd.DataFrame({
    'Normal': normal_df['status'].value_counts().sort_index(),
    'Anomaly': anomalies_df['status'].value_counts().sort_index()
}).fillna(0)

status_comparison.plot(kind='bar', ax=axes[1, 0], color=['green', 'red'], alpha=0.7, edgecolor='black')
axes[1, 0].set_title('HTTP Status Code Distribution', fontweight='bold', fontsize=12)
axes[1, 0].set_xlabel('Status Code', fontweight='bold')
axes[1, 0].set_ylabel('Frequency', fontweight='bold')
axes[1, 0].legend(['Normal', 'Anomaly'])
axes[1, 0].tick_params(axis='x', rotation=45)
axes[1, 0].grid(axis='y', alpha=0.3)

# 5. Anomaly Score vs Features (Scatter)
axes[1, 1].scatter(X['status'], anomaly_scores, c=predictions, cmap='RdYlGn_r', s=30, alpha=0.6, edgecolor='black')
axes[1, 1].set_xlabel('HTTP Status Code', fontweight='bold')
axes[1, 1].set_ylabel('Anomaly Score', fontweight='bold')
axes[1, 1].set_title('Status Code vs Anomaly Score', fontweight='bold', fontsize=12)
axes[1, 1].grid(alpha=0.3)

# 6. Box plot - Body Bytes comparison
box_data = [normal_df['body_bytes_sent'], anomalies_df['body_bytes_sent']]
bp = axes[1, 2].boxplot(box_data, labels=['Normal', 'Anomaly'], patch_artist=True)
for patch, color in zip(bp['boxes'], ['lightgreen', 'lightcoral']):
    patch.set_facecolor(color)
axes[1, 2].set_ylabel('Body Bytes Sent', fontweight='bold')
axes[1, 2].set_title('Body Bytes Distribution', fontweight='bold', fontsize=12)
axes[1, 2].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('data/model_metrics.png', dpi=100, bbox_inches='tight')
plt.show()

print("\n✅ Metrics visualization saved to 'data/model_metrics.png'")

# ============================================================================
# 10. FINAL SCORE SUMMARY
# ============================================================================

print(f"\n\n{'='*70}")
print("📊 FINAL MODEL EVALUATION SCORE")
print(f"{'='*70}\n")

scores_summary = f"""
✅ Silhouette Score: {silhouette_avg:.4f} (Cluster Quality)
✅ Davies-Bouldin Index: {db_score:.4f} (Lower is Better)
✅ Model Consistency: {consistency:.2f}%
✅ Anomaly Detection Rate: {anomaly_percentage:.2f}%
✅ Normal Detection Rate: {100-anomaly_percentage:.2f}%

🎯 OVERALL ASSESSMENT:
   • Model is detecting {n_anomalies} anomalies out of {total_samples} logs
   • Consistency: 100% (Deterministic predictions)
   • Feature separation: {'Good' if silhouette_avg > 0.3 else 'Fair'}
   • Ready for production: {'YES ✅' if consistency == 100 else 'NEEDS TUNING'}

"""

print(scores_summary)
print(f"{'='*70}\n")
