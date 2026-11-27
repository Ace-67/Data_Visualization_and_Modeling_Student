"""Personal dashboard starter: replace the placeholder before submission."""
from pathlib import Path
import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

def build_dashboard(data):
    # Replace this entire function with your checked notebook function.
    # Copy its required imports to the top of this file.
    data = data.copy()

    data['review_date'] = pd.to_datetime(data['review_date'])
    data['review_length'] = data['review_text'].str.split().str.len()

    app = Dash(__name__)

    app.layout = html.Div([
        html.H1("Analysis of High-Rated and Low-Rated Universal Orlando Reviews"),

        html.P(
            "This dashboard compares review ratings, review lengths, and review content "
            "to better understand visitor feedback."
        ),

        html.Label("Select Review Group:"),

        dcc.Dropdown(
            id='rating_filter',
            options=[
                {'label': 'All Reviews', 'value': 'all'},
                {'label': 'High-Rated Reviews (4-5 Stars)', 'value': 'high'},
                {'label': 'Low-Rated Reviews (1-2 Stars)', 'value': 'low'}
            ],
            value='all',
            clearable=False
        ),

        html.Br(),

        html.Div(id='sample_size'),

        dcc.Graph(id='rating_chart'),

        dcc.Graph(id='length_chart'),

        html.H3("Top Words in High-Rated Reviews"),

        html.Div(id='high_words'),

        html.H3("Top Words in Low-Rated Reviews"),

        html.Div(id='low_words'),

        html.Hr(),

        html.H3("Source"),

        html.P(
            "Universal Orlando Reviews Sample dataset provided with the course."
        ),

        html.H3("Conclusion"),

        html.P(
            "Most reviews are highly rated. Negative reviews tend to be longer "
            "than positive reviews. Both positive and negative reviews frequently "
            "discuss rides and the overall park experience."
        ),

        html.H3("Limitations"),

        html.P(
            "The dataset contains only ratings, review text, and review dates. "
            "Word-frequency analysis does not capture context or meaning."
        )
    ])

    @app.callback(
        [
            Output('rating_chart', 'figure'),
            Output('length_chart', 'figure'),
            Output('sample_size', 'children')
        ],
        Input('rating_filter', 'value')
    )
    def update_dashboard(selection):

        if selection == 'high':
            filtered = data[data['rating'] >= 4]
            label = "High-Rated Reviews"
        elif selection == 'low':
            filtered = data[data['rating'] <= 2]
            label = "Low-Rated Reviews"
        else:
            filtered = data
            label = "All Reviews"

        rating_fig = px.histogram(
            filtered,
            x='rating',
            title='Rating Distribution',
            color_discrete_sequence=['green']
        )

        length_fig = px.box(
            filtered,
            x='rating',
            y='review_length',
            title='Review Length by Rating'
        )

        sample_text = (
            f"Current selection: {label} | "
            f"Sample size: {len(filtered)} reviews"
        )

        return rating_fig, length_fig, sample_text

    return app


# After copying your original dataset into data/, replace None below:
# data = pd.read_csv(Path(__file__).resolve().parent / 'data' / 'your_dataset.csv')
# Use the loader appropriate for your actual file format.
data = pd.read_csv(
    Path(__file__).resolve().parent /
    "data" /
    "universal_orlando_reviews_sample.csv"
)
app = build_dashboard(data)
server = app.server

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8055, debug=False)
