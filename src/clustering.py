from sklearn.cluster import KMeans

def cluster_routes(df):

    kmeans = KMeans(n_clusters=3)
    df["Cluster"] = kmeans.fit_predict(df[["Lead Time","Sales"]])

    return df