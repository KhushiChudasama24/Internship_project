import os
import sys
import pandas as pd
from datetime import datetime
from sklearn.ensemble import IsolationForest

# Optional (only if your project needs it)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi_backend.database import SessionLocal
from fastapi_backend.models import Log

# =========================
# LOAD CSV
# =========================
base_dir = os.path.dirname(__file__)
csv_path = os.path.join(base_dir, "nginx_logs.csv")

df = pd.read_csv(csv_path)

if df.empty:
    print("❌ CSV is empty. Run parse_logs.py first")
    exit()


# =========================
# FEATURE ENGINEERING
# =========================

# convert numeric fields
df['status'] = pd.to_numeric(df['status'], errors='coerce')
df['size'] = pd.to_numeric(df['size'], errors='coerce')
df = df.fillna(0)

# extract hour from timestamp
def get_hour(ts):
    try:
        return int(datetime.strptime(ts.split()[0], "%d/%b/%Y:%H:%M:%S").hour)
    except:
        return 0

df['hour_of_day'] = df['timestamp'].apply(get_hour)

# encode categorical features
df['method_encoded'] = df['method'].astype('category').cat.codes
df['path_encoded'] = df['url'].astype('category').cat.codes
df['ua_encoded'] = df['user_agent'].astype('category').cat.codes


# =========================
# ISOLATION FOREST MODEL
# =========================
features = df[
    ['status', 'size', 'method_encoded', 'path_encoded', 'ua_encoded', 'hour_of_day']
]

model = IsolationForest(
    contamination=0.05,   # 5% anomalies expected
    random_state=42
)

model.fit(features)

pred = model.predict(features)

# convert: -1 = anomaly, 1 = normal
df['anomaly'] = [1 if x == -1 else 0 for x in pred]


print("✅ Anomaly detection completed")
print(df['anomaly'].value_counts())


# =========================
# INSERT INTO DATABASE
# =========================
db = SessionLocal()

db.query(Log).delete()
db.commit()

for _, row in df.iterrows():
    log = Log(
        ip=row['ip'],
        timestamp=row['timestamp'],
        method=row['method'],
        url=row['url'],
        http_version=row['http_version'],
        status=int(row['status']),
        size=int(row['size']),
        user_agent=row['user_agent'],
        anomaly=int(row['anomaly'])
    )
    db.add(log)

db.commit()
db.close()

print("✅ Data inserted into DB successfully")









# import sys
# import os

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


# # import os
# # import pandas as pd
# # from datetime import datetime
# # from sklearn.preprocessing import LabelEncoder
# # import json

# # # ✅ FIX PATHS
# # base_dir = os.path.dirname(__file__)
# # csv_path = os.path.join(base_dir, "nginx_logs.csv")

# # df = pd.read_csv(csv_path)

# # # 🚨 SAFETY CHECK
# # if df.empty:
# #     print("❌ CSV is empty. Check parse_logs.py")
# #     exit()

# # # ✅ FEATURE ENGINEERING
# # df['hour_of_day'] = df['timestamp'].apply(
# #     lambda x: int(datetime.strptime(x.split()[0], "%d/%b/%Y:%H:%M:%S").hour)
# # )

# # df['path'] = df['url'].apply(lambda x: x.split('?')[0])

# # df['status'] = pd.to_numeric(df['status'], errors='coerce')
# # df['size'] = pd.to_numeric(df['size'], errors='coerce')

# # df['method_original'] = df['method']

# # df = df.fillna(0)

# # # ✅ ENCODERS
# # method_encoder = LabelEncoder()
# # path_encoder = LabelEncoder()
# # user_agent_encoder = LabelEncoder()

# # df['method'] = method_encoder.fit_transform(df['method'])
# # df['path'] = path_encoder.fit_transform(df['path'])
# # df['user_agent'] = user_agent_encoder.fit_transform(df['user_agent'])

# # # ✅ FEATURES FOR MODEL
# # feature_df = df[['status', 'size', 'method', 'path', 'user_agent', 'hour_of_day']]

# # # ✅ SAVE FEATURES (OPTIONAL)
# # features_path = os.path.join(base_dir, "features.csv")
# # feature_df.to_csv(features_path, index=False)

# # # ✅ SAVE ENCODERS
# # encoder_mappings = {
# #     'method': {
# #         'classes': method_encoder.classes_.tolist(),
# #         'mapping': {label: int(idx) for idx, label in enumerate(method_encoder.classes_)}
# #     },
# #     'path': {
# #         'classes': path_encoder.classes_.tolist(),
# #         'mapping': {label: int(idx) for idx, label in enumerate(path_encoder.classes_)}
# #     },
# #     'user_agent': {
# #         'classes': user_agent_encoder.classes_.tolist(),
# #         'mapping': {label: int(idx) for idx, label in enumerate(user_agent_encoder.classes_)}
# #     }
# # }

# # encoder_path = os.path.join(base_dir, "encoder_mappings.json")

# # with open(encoder_path, "w") as f:
# #     json.dump(encoder_mappings, f, indent=4)

# # # ✅ SAVE FINAL PROCESSED CSV
# # output_path = os.path.join(base_dir, "nginx_logs.csv")
# # df.to_csv(output_path, index=False)

# # print("✅ Processed CSV saved successfully!")
# # print(df.head())






# import pandas as pd
# from fastapi_backend.database import SessionLocal
# from fastapi_backend.models import Log

# # Load CSV
# base_dir = os.path.dirname(__file__)
# csv_path = os.path.join(base_dir, "nginx_logs.csv")

# df = pd.read_csv(csv_path)

# df['is_anomaly'] = df['anomaly'].apply(lambda x: 1 if int(x) == 1 else 0) if 'anomaly' in df.columns else 0

# # Connect DB
# db = SessionLocal()

# # Insert data
# for _, row in df.iterrows():
#     log = Log(
#         ip=row['ip'],
#         timestamp=row['timestamp'],
#         method=row['method'],  # use this if no method_original
#         url=row['url'],
#         http_version=row['http_version'],
#         status=int(row['status']),
#         size=int(row['size']),
#         user_agent=row['user_agent'],
#         # anomaly=int(row['anomaly']) if 'anomaly' in df.columns else 0
#         anomaly = int(row['is_anomaly']) if 'is_anomaly' in df.columns else 0
#     )
#     db.add(log)

# db.commit()
# db.close()

# print("✅ Data inserted into DB")


