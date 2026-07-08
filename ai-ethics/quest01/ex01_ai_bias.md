# Part A: Build Your Foundation(no AI first)

1. AI model bias in Facial recognition: Ai model struggles with accuracy when it comes to certain group of people eg. people of color, women etc

2. This bias is caused by underepresentation of     certain demographics such as race, gender etc. in the dataset. for instance, if 90% of images in the dataset are caucasian faces, the model will favour the majority and there will be errors when it comes to other races because there is not enough faces to cross reference.

3. Data balancing: This is a technique where imbalances in training datasets are corrected by ensuring that all classes re represented equally.

# Part B: Strategic AI Use

“While data balancing is important, bias can also arise from differences in data quality, labeling practices, optimization goals, and societal inequalities embedded in data sources. Therefore, mitigation should include fairness-aware training objectives, intersectional evaluation, bias audits, and continuous monitoring after deployment.”


Here’s a **straight-to-the-point version**:

---

# Causes of Bias in Facial Recognition

1. **Underrepresentation**
   Some demographic groups (race, gender, age) appear less in training data.

2. **Data Quality Differences**
   Images of certain groups may have poorer lighting, resolution, or angles.

3. **Labeling Bias**
   Incorrect or oversimplified demographic labels during annotation.

4. **Optimization Bias**
   Models optimize for overall accuracy, not fairness across groups.

5. **Historical / Structural Bias**
   Training data may reflect societal inequalities (e.g., overrepresentation in certain datasets).

6. **Intersectional Bias**
   Errors increase for people at overlapping identities (e.g., race + gender).

7. **Deployment Bias**
   Real-world conditions differ from training data (lighting, environment, camera quality).

---

# Solutions / Mitigations

1. **Balanced & High-Quality Data Collection**
   Ensure equal representation and similar image quality across groups.

2. **Careful & Inclusive Labeling**
   Improve annotation accuracy and avoid oversimplified categories.

3. **Fairness-Aware Training**
   Use loss functions or constraints that reduce performance gaps between groups.

4. **Per-Group Evaluation**
   Measure accuracy separately for each demographic and intersectional group.

5. **Bias Audits & Testing Before Deployment**
   Conduct fairness testing prior to release.

6. **Ongoing Monitoring**
   Continuously check for bias after deployment.

7. **Diverse Development Teams**
   Include varied perspectives during system design and testing.

---

## Edge cases: My predictions

1. **Healthcare**
    Certain groups of people will be less attended to than others

2. **Hiring**
    People in a certain class will be at an unfair disadvantage more than others

3. **Criminal Justice**
    people in certain demographics will be seen more as offenders than others whic will cause over policing.


---

Here’s **AI's direct explanation** of what happens specifically when *facial recognition bias* affects these sectors:

---

# 1 Healthcare

### What Happens:

* Patient identification systems misidentify certain racial groups more often.
* Facial-analysis tools used for diagnosing genetic conditions perform worse on underrepresented populations.
* Emotion or pain-detection systems misinterpret facial expressions.

### Real-World Implications:

* Medical records mixed up (wrong patient, wrong treatment).
* Delayed or incorrect diagnoses.
* Inequitable care quality.
* Increased medical risk for already vulnerable groups.
* Loss of trust in healthcare technology.

In healthcare, misidentification isn’t just inconvenient — it can be dangerous.

---

# 2 Hiring

### What Happens:

* Video interview AI analyzes facial expressions and penalizes certain facial features or expressions.
* Candidates from some racial or ethnic groups are misclassified or scored lower.
* Emotion-recognition systems misinterpret expressions due to cultural differences.

### Real-World Implications:

* Qualified candidates unfairly rejected.
* Reduced workforce diversity.
* Discrimination at scale.
* Legal consequences for employers.
* Reinforcement of workplace inequality.

Because hiring decisions affect income and opportunity, bias can limit long-term economic mobility.

---

# 3 Criminal Justice

### What Happens:

* Higher false-positive rates for certain racial groups.
* Innocent individuals misidentified as suspects.
* Surveillance systems disproportionately flag certain communities.

### Real-World Implications:

* Wrongful arrests.
* Detention of innocent people.
* Harsher scrutiny of marginalized communities.
* Over-policing and civil rights violations.
* Erosion of public trust in law enforcement.

In criminal justice, even small accuracy gaps can lead to severe consequences.

---

# Part C: Critical Reflection

* I completed 50% before using AI
* AI amplified my thinking and brought to my notice cases I had not accounted for
* AI amplified my thinking
* i could explain this concept to someone without AI