import statistics as st

data = [12, 15, 18, 15, 22, 25, 15, 30]
print("Data:",data)

mean_val = st.mean(data)
print("Mean: ", mean_val)

median_val = st.median(data)
print("Median: ", median_val)

mode_val = st.mode(data)
print("Mode: ", mode_val)

sam_variance = st.variance(data)
print("Sample Variance: ",sam_variance)

sam_std_dev = st.stdev(data)
print("Sample Standard Deviation: ",sam_std_dev)

pop_variance = st.pvariance(data)
print("Population Variance: ",pop_variance)

pop_std_dev = st.pstdev(data)
print("Population Standard Deviation: ",pop_std_dev)