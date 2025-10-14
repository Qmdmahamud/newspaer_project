// API থেকে আর্টিকেল লোড করা
async function loadArticles() {
  const res = await fetch('http://127.0.0.1:8000/api/news/articles/');
  const data = await res.json();

  let container = document.getElementById('articles');
  if (container) {
    container.innerHTML = data.map(article => `
      <div class="article">
        <h3>${article.headline}</h3>
        <p>${article.body.slice(0, 100)}...</p>
        <p><b>Category:</b> ${article.category.name}</p>
        <p><b>Author:</b> ${article.author}</p>
      </div>
    `).join('');
  }
}

document.addEventListener('DOMContentLoaded', loadArticles);
