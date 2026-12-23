# CineMatch – Movie Recommendation System

CineMatch is a movie recommendation project built with Python. It uses movie descriptions and metadata to find titles with similar content. The project includes a Jupyter notebook for preparing the data and a Streamlit interface for selecting a movie and viewing recommendations.

## Table of contents

- [Project goal](#project-goal)
- [What the project does](#what-the-project-does)
- [How the recommendation method works](#how-the-recommendation-method-works)
- [Recommendation workflow](#recommendation-workflow)
- [Dataset](#dataset)
- [Technologies and libraries](#technologies-and-libraries)
- [Screenshots](#screenshots)
- [Project structure](#project-structure)
- [Run the project locally](#run-the-project-locally)
- [Configure the TMDB API key](#configure-the-tmdb-api-key)
- [Limitations and possible improvements](#limitations-and-possible-improvements)
- [Resume-ready summary](#resume-ready-summary)

## Project goal

Movie catalogues can contain thousands of titles, which makes it difficult to discover films similar to one a viewer already enjoys. CineMatch represents movies using selected text and metadata fields, compares those representations, and returns titles with the closest content profiles.

This is **content-based filtering**. Recommendations depend on movie information such as its overview, genres, keywords, cast, and director. The system does not use user accounts, ratings, watch history, or recommendations from other users.

## What the project does

1. The user selects a movie from the prepared catalogue.
2. The app looks up that movie's row in the precomputed similarity matrix.
3. It ranks the other movies by similarity and selects the top ten.
4. It requests poster information from TMDB for those titles and displays the recommendations in rows of five.

The movie dictionary and similarity matrix are stored in `data/model/`. The app loads these prepared files when it starts. It does not rebuild the recommendation model each time a user opens the page.

## How the recommendation method works

### 1. Build a movie content description

The notebook reads the movie and credits CSV files and merges them by title. It keeps each movie's ID and title along with its overview, genres, keywords, cast, and crew. It removes rows with missing values before building the text features.

The notebook parses the genres and keywords, takes up to three cast names, and finds the director from the crew data. It joins these values with the movie overview into a single `tags` string for each movie.

### 2. Normalize words with Porter stemming

The notebook uses NLTK's `PorterStemmer` to reduce words to a common stem by removing or simplifying endings. This can help words with related forms contribute to similar feature vectors. Stemming is a text normalization step; it does not understand the meaning of a sentence.

### 3. Convert text into numeric features

`CountVectorizer` from scikit-learn turns the `tags` strings into a bag-of-words matrix. Each column corresponds to a selected word feature, and each movie gets a vector describing which features occur in its text. The notebook removes English stop words and limits the vocabulary to at most 5,000 features.

This representation is based on word occurrence. It does not capture word order or contextual meaning.

### 4. Compare movies with cosine similarity

The notebook calculates cosine similarity between the movie vectors. Cosine similarity compares the direction of two vectors: a higher score means their selected word features are more alike.

The resulting matrix stores a similarity score for each pair of movies. The app selects the row for the chosen title, sorts its scores, skips the selected movie itself, and displays the next ten titles.

## Recommendation workflow

```text
TMDB movie and credits CSVs
             ↓
Merge and select movie fields
             ↓
Build tags from overview and metadata
             ↓
Porter stemming
             ↓
CountVectorizer word-count vectors
             ↓
Cosine similarity matrix
             ↓
Pick a title → rank similar rows → show top ten
```

## Dataset

The project uses the [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata), which is provided here as two CSV files:

| File | Contents used by the notebook |
| --- | --- |
| `data/raw/tmdb_5000_movies.csv` | Movie IDs, titles, overviews, genres, and keywords |
| `data/raw/tmdb_5000_credits.csv` | Cast and crew information |

The notebook combines these files to prepare movie tags and the saved recommendation data. The app uses the prepared pickle files in `data/model/`.

## Technologies and libraries

| Technology | Role in the project |
| --- | --- |
| Python 3.12 | Project language and runtime |
| Streamlit | Movie selection and recommendation interface |
| pandas | Reading CSV data and handling movie tables |
| NumPy | Numeric arrays and similarity data in the notebook |
| scikit-learn | `CountVectorizer` and cosine similarity |
| NLTK | Porter stemming |
| requests | Calls to the TMDB API for poster information |
| pickle | Saves and loads prepared movie and similarity data |

## Screenshots

### Superman recommendations

![CineMatch showing recommendations for Superman](screenshots/test1.png)

### Harry Potter recommendations

![CineMatch showing recommendations for Harry Potter and the Goblet of Fire](screenshots/test2.png)

### Spider-Man recommendations

![CineMatch showing recommendations for Spider-Man 3](screenshots/test3.png)

## Project structure

```text
Movie_Recommender_Systems_Project/
├── app.py
├── Movie_Recommender_system.ipynb
├── data/
│   ├── model/
│   │   ├── movie_dict.pkl
│   │   └── similarity.pkl
│   └── raw/
│       ├── tmdb_5000_credits.csv
│       └── tmdb_5000_movies.csv
├── screenshots/
│   ├── test1.png
│   ├── test2.png
│   └── test3.png
└── .streamlit/
    └── secrets.toml  # local key file; do not commit
```

## Run the project locally

The commands below use PowerShell on Windows and Python 3.12. Replace the GitHub placeholders with your repository details.

```powershell
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPOSITORY>.git
cd <YOUR_REPOSITORY>
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install streamlit pandas requests numpy scikit-learn nltk
python -m streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. Open that address in a browser to use the movie selector.

The listed packages cover both the app and the notebook. The Streamlit app uses Streamlit, pandas, and requests directly. The notebook additionally imports NumPy, scikit-learn, and NLTK.

## Configure the TMDB API key

The app calls TMDB to retrieve posters. For local use, create `.streamlit/secrets.toml` in the cloned project and put your own key in it:

```toml
TMDB_API_KEY = "your_tmdb_api_key"
```

The app reads the setting with `st.secrets["TMDB_API_KEY"]`. Add `.streamlit/secrets.toml` to `.gitignore` before staging files, and never commit the key. In the current code, the key is accessed when the app requests posters after **Recommend** is selected.

## TMDB attribution

Poster information and images are retrieved from TMDB. This product uses the TMDB API but is not endorsed or certified by TMDB. See [TMDB's attribution requirements](https://developer.themoviedb.org/docs/faq) and [logos and attribution guidance](https://www.themoviedb.org/about/logos-attribution).

## Limitations and possible improvements

- Recommendations are based on the selected dataset fields and do not use personal preferences or ratings.
- Bag-of-words features do not represent word order or contextual meaning.
- The model uses a precomputed similarity matrix; recommendations do not change based on feedback during app use.
- Poster retrieval requires a valid TMDB API key and network access.
- Possible next steps include evaluating recommendation quality, adding user feedback, caching poster requests, and showing more movie details.

## Resume-ready summary

**CineMatch — Content-Based Movie Recommendation System**

Built a movie recommendation system that represents films using overview and metadata features, then ranks similar titles with CountVectorizer and cosine similarity. Used NLTK Porter stemming and TMDB poster retrieval, with a Streamlit interface.
