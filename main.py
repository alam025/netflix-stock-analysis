#!/usr/bin/env python
# coding: utf-8

# # NETFLIX STOCK ANALYSIS PROJECT

# In[1]:

# Add all necessary imports
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import plotly.express as px


# In[ ]:


# Add data loading code
df = pd.read_csv(r"C:\Users\alamm\Downloads\Netflix.csv")



# In[ ]:
# Add data preview commands

df


# In[ ]:


df.head()


# In[ ]:

# Add plotting configuration
sns.set(rc={'figure.figsize':(10,5)})


# In[ ]:

# Add date parsing and indexing
# df['Date']=pd.to_datetime(df['Date'])
df.set_index("Date",inplace=True)
df.head()


# In[ ]:

# Add volume analysis visualization
sns.lineplot(x=df.index,y=df['Volume'],label='Volume')
plt.title('Volume of stock versus time')


# In[ ]:

# Add price comparison plot
df.plot(y=['High','Close','Open'],title='Netflix Stock Prize')


# In[ ]:

# Add comprehensive date handling
df = pd.read_csv(r"C:\Users\alamm\Downloads\Netflix.csv")

# Ensure 'Date' column is parsed correctly
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)

# Ensure index is datetime
if not pd.api.types.is_datetime64_any_dtype(df.index):
    df.index = pd.to_datetime(df.index)

# Verify column names and index type
print("Columns:", df.columns)
print("Index dtype:", df.index.dtype)

# Plotting
try:
    fig, (ax1, ax2, ax3) = plt.subplots(3, figsize=(15, 10))

    df.groupby(df.index.day).mean().plot(y='Volume', ax=ax1, xlabel='Day')
    df.groupby(df.index.month).mean().plot(y='Volume', ax=ax2, xlabel='Month')
    df.groupby(df.index.year).mean().plot(y='Volume', ax=ax3, xlabel='Year')

    plt.show()
except AttributeError as e:
    print(f"AttributeError: {e}")
except Exception as e:
    print(f"An error occurred: {e}")


# In[ ]:


a=df.sort_values(by='High',ascending=False).head(5)
a['High']


# In[ ]:


b=px.scatter(df,x=df.index.year,y='High',)
b.show()


# In[ ]:


a=df.sort_values(by='Low',ascending=True).head(5)
a['Low']


# In[ ]:


fig,axes=plt.subplots(nrows=1,ncols=2,sharex=True,figsize=(12,5))
fig.suptitle('High & Low values Stock Per period of time',fontsize=18)
sns.lineplot(ax=axes[0],y=df["High"],x=df.index,color='green')
sns.lineplot(ax=axes[1],y=df["Low"],x=df.index,color='Red')


# In[ ]: