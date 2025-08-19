import matplotlib.pyplot as plt

# Sample Dataset
marks = [45, 56, 78, 88, 34, 60, 71, 49, 53, 67, 95, 100, 37, 43, 80]

# Configure bin ranges (e.g., 0-10, 11-20, ..., 91-100)
# We add 101 to the last bin edge to ensure marks up to and including 100 are counted in the 91-100 range.
bins = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 101]

# Create the histogram
plt.hist(marks, bins=bins, edgecolor='red')

# Add labels and title
plt.xlabel('Marks Range')
plt.ylabel('Number of Students')
plt.title('Distribution of Student Marks')

# Add grid lines for readability
plt.grid(True)

# Display the plot
plt.show()