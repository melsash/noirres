/**
 * PhishGuard — вспомогательные утилиты
 * Основная логика встроена в templates/index.html
 */

// Toast уведомление
function showToast(msg, type = 'info') {
  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.style.borderColor = type === 'error' ? 'var(--danger)' : 'var(--accent)';
  toast.textContent = msg;
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

// Копировать текст в буфер
function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => showToast(' Скопировано!'));
}
