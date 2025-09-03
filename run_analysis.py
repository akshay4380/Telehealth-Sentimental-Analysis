#!/usr/bin/env python3
"""Run simple analysis on synthetic telehealth dataset."""
import re, pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / 'data' / 'telehealth_reviews.csv')

pos_words = set(["convenient","clearly","easy","listened","helpful","good","kind","saved"])
neg_words = set(["long","freezing","hard","unclear","confusing","dropped","trouble","wait"])

def score_comment(text):
    words = re.findall(r"[a-z']+", text.lower())
    pos = sum(1 for w in words if w in pos_words)
    neg = sum(1 for w in words if w in neg_words)
    if pos > neg:
        return 'positive'
    elif neg > pos:
        return 'negative'
    else:
        return 'neutral'

df['sentiment_pred'] = df['comment'].apply(score_comment)

sent_counts = df['sentiment_pred'].value_counts().to_frame(name='count')
ax = sent_counts.plot(kind='bar', legend=False, rot=0, title='Predicted Sentiment — Overall')
ax.set_xlabel('Sentiment'); ax.set_ylabel('Count')
plt.tight_layout()
plt.savefig(ROOT / 'charts' / 'sentiment_overall.png', dpi=200)
plt.close()

platform_counts = df.groupby(['platform','sentiment_pred']).size().unstack(fill_value=0)
ax = platform_counts.plot(kind='bar', rot=0, title='Sentiment by Platform')
ax.set_xlabel('Platform'); ax.set_ylabel('Count')
plt.tight_layout()
plt.savefig(ROOT / 'charts' / 'sentiment_by_platform.png', dpi=200)
plt.close()

region_counts = df.groupby(['region','sentiment_pred']).size().unstack(fill_value=0)
ax = region_counts.plot(kind='bar', rot=0, title='Sentiment by Region')
ax.set_xlabel('Region'); ax.set_ylabel('Count')
plt.tight_layout()
plt.savefig(ROOT / 'charts' / 'sentiment_by_region.png', dpi=200)
plt.close()

print('Analysis complete. Charts saved to charts/.')
