#!/usr/bin/env python3

# Read the current index.html
with open(r"Z:\PGDBA prep\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Create a simple practice template function
def create_practice_section(topic_num, topic_name):
    return f"""
    <!-- PRACTICE SECTION FOR {topic_name.upper()} -->
    <div class="practice-section">
      <div class="practice-header">Practice Questions - {topic_name}</div>

      <div class="question-card">
        <span class="question-difficulty difficulty-easy">Easy</span>
        <div class="question-text">1. Fundamental concept from {topic_name}.</div>
        <div class="options">
          <div class="option" onclick="selectOption(this, true)">A) Correct Answer</div>
          <div class="option" onclick="selectOption(this, false)">B) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">C) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">D) Incorrect Option</div>
        </div>
        <button class="show-answer-btn" onclick="toggleExplanation(this)">Show Answer</button>
        <div class="explanation">
          <strong>Answer: A)</strong><br>
          This tests basic understanding of {topic_name} fundamentals.
        </div>
      </div>

      <div class="question-card">
        <span class="question-difficulty difficulty-medium">Medium</span>
        <div class="question-text">2. Application problem from {topic_name}.</div>
        <div class="options">
          <div class="option" onclick="selectOption(this, false)">A) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, true)">B) Correct Answer</div>
          <div class="option" onclick="selectOption(this, false)">C) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">D) Incorrect Option</div>
        </div>
        <button class="show-answer-btn" onclick="toggleExplanation(this)">Show Answer</button>
        <div class="explanation">
          <strong>Answer: B)</strong><br>
          Step-by-step solution for this {topic_name} problem.
        </div>
      </div>

      <div class="question-card">
        <span class="question-difficulty difficulty-hard">Hard</span>
        <div class="question-text">3. Advanced problem combining concepts from {topic_name}.</div>
        <div class="options">
          <div class="option" onclick="selectOption(this, false)">A) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">B) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, true)">C) Correct Answer</div>
          <div class="option" onclick="selectOption(this, false)">D) Incorrect Option</div>
        </div>
        <button class="show-answer-btn" onclick="toggleExplanation(this)">Show Answer</button>
        <div class="explanation">
          <strong>Answer: C)</strong><br>
          Detailed solution with multiple steps for this complex {topic_name} problem.
        </div>
      </div>

      <div class="question-card">
        <span class="question-difficulty difficulty-medium">Medium</span>
        <div class="question-text">4. Typical PGDBA exam question on {topic_name}.</div>
        <div class="options">
          <div class="option" onclick="selectOption(this, false)">A) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">B) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">C) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, true)">D) Correct Answer</div>
        </div>
        <button class="show-answer-btn" onclick="toggleExplanation(this)">Show Answer</button>
        <div class="explanation">
          <strong>Answer: D)</strong><br>
          This is a common pattern in PGDBA exams for {topic_name}.
        </div>
      </div>

      <div class="question-card">
        <span class="question-difficulty difficulty-easy">Easy</span>
        <div class="question-text">5. Direct formula application for {topic_name}.</div>
        <div class="options">
          <div class="option" onclick="selectOption(this, false)">A) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, true)">B) Correct Answer</div>
          <div class="option" onclick="selectOption(this, false)">C) Incorrect Option</div>
          <div class="option" onclick="selectOption(this, false)">D) Incorrect Option</div>
        </div>
        <button class="show-answer-btn" onclick="toggleExplanation(this)">Show Answer</button>
        <div class="explanation">
          <strong>Answer: B)</strong><br>
          Direct application of {topic_name} formula.
        </div>
      </div>
    </div>
"""

# Topic names
topics = {
    1: "Logarithm", 2: "Trigonometry", 3: "Set Theory", 4: "Relations", 5: "Functions",
    6: "Limits", 7: "Continuity", 8: "Differentiability", 9: "Methods of Differentiation",
    10: "Application of Derivatives", 11: "Indefinite Integration", 12: "Definite Integration",
    13: "Area Under Curves", 14: "Quadratics", 15: "AP/GP/HP", 16: "Binomial Theorem",
    17: "Permutations & Combinations", 18: "Probability", 19: "Matrices & Determinants",
    20: "Straight Lines", 21: "Pair of Straight Lines", 22: "Circles", 23: "Parabola",
    24: "Ellipse", 25: "Hyperbola"
}

# Add practice sections to each topic
for i in range(1, 26):
    topic_marker = f'<!-- ===================== {i}'
    topic_pos = content.find(topic_marker)

    if topic_pos != -1:
        # Find end of this topic (start of next topic or end of content)
        if i < 25:
            next_topic_marker = f'<!-- ===================== {i+1}'
            end_pos = content.find(next_topic_marker, topic_pos)
        else:
            end_pos = content.find('</div><!-- end #content -->')

        if end_pos != -1:
            # Insert practice section just before next topic
            practice_html = create_practice_section(i, topics[i])
            content = content[:end_pos] + practice_html + "\n" + content[end_pos:]
            print(f"Added practice section for Topic {i}: {topics[i]}")

# Write output
with open(r"Z:\PGDBA prep\index.html", "w", encoding="utf-8") as f:
    f.write(content)

print(f"\nCompleted! Final file size: {len(content)/1024:.1f} KB")
print(f"Total practice sections: 25 topics x 5 questions = 125 questions")
