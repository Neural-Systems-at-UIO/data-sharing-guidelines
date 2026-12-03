// The two parts of the EBRAINS look that docs/stylesheets/ebrains.css needs markup for. A page keeps its content and
// its order without this script; it only loses the step circles and the language labels.

(function () {
  "use strict";

  // A step heading is an h2 that starts with a number and a full stop: "## 1. Create the repository".
  const STEP_HEADING = /^(\d+)\.\s+/;

  function isStepHeading(element) {
    const firstNode = element.firstChild;
    return (
      element.tagName === "H2" &&
      firstNode !== null &&
      firstNode.nodeType === Node.TEXT_NODE &&
      STEP_HEADING.test(firstNode.data)
    );
  }

  // Splits "1. Title" into a span for the number, which the stylesheet draws as a circle, and a span for the full
  // stop, which the stylesheet hides from the eye only. The text of the heading stays "1. Title".
  function markStepNumber(heading) {
    const textNode = heading.firstChild;
    const match = STEP_HEADING.exec(textNode.data);

    const number = document.createElement("span");
    number.className = "eb-step-number";
    number.textContent = match[1];

    const separator = document.createElement("span");
    separator.className = "eb-step-separator";
    separator.textContent = match[0].slice(match[1].length);

    textNode.data = textNode.data.slice(match[0].length);
    heading.insertBefore(separator, textNode);
    heading.insertBefore(number, separator);
  }

  // Wraps each run of steps in a div.eb-steps, which the stylesheet gives the vertical line. A run starts at a step
  // heading and ends before the next h2 that is not a step heading, or at the end of the page.
  function wrapSteps(article) {
    let wrapper = null;
    for (const element of Array.from(article.children)) {
      if (isStepHeading(element)) {
        if (wrapper === null) {
          wrapper = document.createElement("div");
          wrapper.className = "eb-steps";
          article.insertBefore(wrapper, element);
        }
        markStepNumber(element);
      } else if (element.tagName === "H2") {
        wrapper = null;
      }
      if (wrapper !== null) {
        wrapper.appendChild(element);
      }
    }
  }

  // Copies the language of a code block from its class, "language-python", to data-language, which the stylesheet
  // prints in the top bar of the block. A block without a language has the class "language-text" and keeps the
  // stylesheet's label, "Code".
  function labelCodeBlocks(article) {
    const LANGUAGE_CLASS = /^language-(.+)$/;
    for (const block of article.querySelectorAll(".highlight")) {
      for (const className of block.classList) {
        const match = LANGUAGE_CLASS.exec(className);
        if (match !== null && match[1] !== "text") {
          block.dataset.language = match[1];
        }
      }
    }
  }

  function applyLook() {
    const article = document.querySelector(".md-content__inner");
    if (article === null) {
      return;
    }
    wrapSteps(article);
    labelCodeBlocks(article);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyLook);
  } else {
    applyLook();
  }
})();
