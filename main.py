from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Annotated, Literal
from database import get_all_articles, get_article_by_id, create_article, update_article, delete_article
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "error": "VALIDATION_ERROR",
            "message": "입력값이 올바르지 않습니다."
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    if exc.status_code == 404:
        return JSONResponse(
            status_code=404,
            content={
                "error": "ARTICLE_NOT_FOUND",
                "message": "해당 기사를 찾을 수 없습니다."
            }
        )


class ArticleInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=5000)
    author: str = Field(min_length=1, max_length=30)
    category: Literal["TECH", "SOCIETY", "CULTURE"]

    @field_validator("title", "content", "author")
    @classmethod
    def check_not_blank(cls, value):
        if not value.strip():
            raise ValueError("공백만 입력할 수 없습니다.")
        return value

@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/api/articles")
def list_articles():
    articles = get_all_articles()

    return {
        "articles": articles,
        "total": len(articles)
    }


@app.get("/api/articles/{id}")
def get_article(id: Annotated[int, Path(ge=1)]):
    article = get_article_by_id(id)

    if article is None:
        raise HTTPException(
            status_code=404,
            detail="ARTICLE_NOT_FOUND"
        )

    return article

@app.post("/api/articles", status_code=201)
def create_new_article(article: ArticleInput):
    article_id = create_article(
        article.title,
        article.content,
        article.author,
        article.category
    )

    return get_article_by_id(article_id)


@app.put("/api/articles/{id}")
def update_existing_article(id: Annotated[int, Path(ge=1)], article: ArticleInput):
    existing_article = get_article_by_id(id)

    if existing_article is None:
        raise HTTPException(
            status_code=404,
            detail="ARTICLE_NOT_FOUND"
        )

    update_article(
        id,
        article.title,
        article.content,
        article.author,
        article.category
    )

    return get_article_by_id(id)


@app.delete("/api/articles/{id}", status_code=204)
def delete_existing_article(id: Annotated[int, Path(ge=1)]):
    existing_article = get_article_by_id(id)

    if existing_article is None:
        raise HTTPException(
            status_code=404,
            detail="ARTICLE_NOT_FOUND"
        )

    delete_article(id)

    return None