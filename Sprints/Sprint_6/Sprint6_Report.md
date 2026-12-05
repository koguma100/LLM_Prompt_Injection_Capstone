# Sprint 6 Report (11/1/26 to 12/3/26)
## YouTube link of Sprint * Video (Make this video unlisted)
https://youtu.be/N8ie90VuzxY
* Sprint contents end at around 20 minute mark

## What's New (User Facing)
* Bag of Words model has been replaced with a more accurate Random Forest model.
* Implemented hyperparameter optimization module in training folder.

## Work Summary (Developer Facing)
We completed all the features we planned to complete as well as final results. We also improved performance of the system with hyperparameter tuning of the random forest model.


## Unfinished Work
If applicable, explain the work you did not finish in this sprint. For issues/user stories in the current sprint that have not been closed, (a) any progress toward completion of the issues has been clearly tracked (by checking the checkboxes of acceptance criteria),
(b) a comment has been added to the issue to explain why the issue could not be completed (e.g., "we ran out of time" or "we did not anticipate it would be so much work"), and 
(c) the issue is added to a subsequent sprint, so that it can be addressed later.

While hyperparameter tuning through various exploration methods such as randomized search, grid search, and Bayesian optimization have improved our random forest model’s statistics, we believe that it may be facing an unanticipated overfitting issue. As such, we ran out of time and solving the overfitting issue was not possible in this sprint.

## Completed Issues/User Stories
Here are links to the issues that we completed in this sprint:
* https://github.com/koguma100/LLM_Prompt_Injection_Capstone/issues/33
* https://github.com/koguma100/LLM_Prompt_Injection_Capstone/issues/33
* https://github.com/koguma100/LLM_Prompt_Injection_Capstone/issues/32

## Incomplete Issues/User Stories
Here are links to issues we worked on but did not complete in this sprint:
* https://github.com/koguma100/LLM_Prompt_Injection_Capstone/issues/34 
The issue was unforeseen and as such we were unable to resolve it in time.

## Code Files for Review
Please review the following code files, which were actively developed during this sprint, for quality:
* random_hyperparam_testing.py(https://github.com/koguma100/LLM_Prompt_Injection_Capstone/tree/main/code/training/random_hyperparam_testing.py)

## Retrospective Summary
Here's what went well:
* We have made our preparations for the final presentation
* We’ve performed some hyperparameter tuning to improve performance of learned detector
* We successfully retrieved all final test results

Here's what we'd like to improve:
* We believe there may be an overfitting problem with the random forest learned detector.
* The Ollama model is too heavy to run on a free cloud computing platform in a reasonable timeframe

Here are changes we plan to implement in the next sprint:
* We will not have another sprint to implement changes.
