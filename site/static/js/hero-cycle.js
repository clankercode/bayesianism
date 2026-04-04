(function() {
  'use strict';

  var container = document.getElementById('evidenceContainer');
  var paren = document.getElementById('floatingParen');
  var measurer = document.getElementById('hero-measurer');
  if (!container || !paren || !measurer) return;

  var items = Array.prototype.slice.call(container.querySelectorAll('.cycle-item'));
  if (items.length === 0) return;

  var current = 0;
  var timer = null;

  function getDisplayTime(item) {
    var words = item.textContent.trim().split(/\s+/).length;
    var readTime = (words * 60 / 150) * 1000;
    return Math.max(4000, readTime);
  }

  function findTextEnd(item) {
    var text = item.textContent;
    if (!text.trim()) return { x: 0, y: 0 };

    var range = document.createRange();
    var textNode = item.firstChild;
    if (!textNode || textNode.nodeType !== 3) return { x: 0, y: 0 };

    range.setStart(textNode, Math.max(0, text.length - 1));
    range.setEnd(textNode, text.length);
    var rect = range.getBoundingClientRect();
    var containerRect = container.getBoundingClientRect();

    return {
      x: rect.right - containerRect.left,
      y: rect.top - containerRect.top
    };
  }

  function positionParen(itemIndex) {
    var item = items[itemIndex];
    var end = findTextEnd(item);
    paren.style.left = (end.x + 4) + 'px';
    paren.style.top = (end.y - 8) + 'px';
  }

  function showItem(index) {
    items[current].classList.remove('active');
    current = index;
    items[current].classList.add('active');

    setTimeout(function() {
      positionParen(current);
    }, 50);

    var duration = getDisplayTime(items[current]);
    timer = setTimeout(function() {
      showItem((current + 1) % items.length);
    }, duration);
  }

  function init() {
    var areaWidth = container.parentElement.offsetWidth;
    measurer.style.width = areaWidth + 'px';

    var maxHeight = 0;
    items.forEach(function(item) {
      measurer.textContent = item.textContent;
      var h = measurer.offsetHeight;
      if (h > maxHeight) maxHeight = h;
    });

    // Fix container height — page below never moves
    container.style.height = (maxHeight + 50) + 'px';
    container.style.position = 'relative';

    positionParen(0);

    var duration = getDisplayTime(items[0]);
    timer = setTimeout(function() {
      showItem(1);
    }, duration);
  }

  document.fonts.ready.then(function() {
    requestAnimationFrame(function() {
      requestAnimationFrame(init);
    });
  });
})();
