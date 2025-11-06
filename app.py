"""
Simple Streamlit App for Daraz Product Scraper
"""

import streamlit as st
from scraper import scrape_daraz
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Daraz Product Scraper",
    page_icon="",
    layout="wide"
)

# Title
st.title("Daraz Product Scraper")
st.markdown("Search for products on Daraz.com.np and view results in a table")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    
    # Search query input
    search_query = st.text_input(
        "Enter product name",
        placeholder="e.g., facewash",
        help="Enter the product you want to search for"
    )
    
    # Maximum pages
    max_pages = st.slider(
        "Number of pages",
        min_value=1,
        max_value=10,
        value=3,
        step=1,
        help="Number of pages to scrape"
    )
    
    # Search button
    search_button = st.button("Search Products", type="primary", use_container_width=True)

# Main content area
if search_button:
    if not search_query:
        st.warning("Please enter a product name to search")
    else:
        # Show loading message
        with st.spinner(f"Searching for '{search_query}'... This may take a minute or two."):
            try:
                # Call scraper function (set max_results to very high number to scrape all products on pages)
                results = scrape_daraz(
                    search_query=search_query,
                    max_results=1000,  # Very high number so it only stops at max_pages
                    max_pages=max_pages
                )
                
                # Display results
                if results:
                    st.success(f"Found {len(results)} products!")
                    
                    # Display statistics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Products", len(results))
                    with col2:
                        st.metric("Pages Scraped", max_pages)
                    with col3:
                        # Calculate average price if possible
                        try:
                            prices = [r['price'] for r in results if r['price']]
                            st.metric("Products with Price", len(prices))
                        except:
                            st.metric("Products", len(results))
                    
                    # Create DataFrame for better display
                    df = pd.DataFrame(results)
                    
                    # Display table
                    st.subheader("Product Results")
                    st.dataframe(
                        df,
                        width='stretch',
                        hide_index=True,
                        column_config={
                            "name": st.column_config.TextColumn(
                                "Product Name",
                                width="large"
                            ),
                            "price": st.column_config.TextColumn(
                                "Price",
                                width="medium"
                            ),
                            "sold": st.column_config.TextColumn(
                                "Sold",
                                width="small"
                            )
                        }
                    )
                    
                    # Download button
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="Download Results as CSV",
                        data=csv,
                        file_name=f"daraz_{search_query}_results.csv",
                        mime="text/csv"
                    )
                else:
                    st.error("No products found. Please try a different search term.")
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Try again or check your internet connection")

else:
    # Show instructions when app first loads
    st.info("Enter a product name in the sidebar and click 'Search Products' to start scraping")
    
    # Example
    st.markdown("###Example")
    st.code("""
    Search Query: facewash
    Number of Pages: 3
    
    This will search for 'facewash' and return all products 
    from the first 3 pages of results.
    """)
