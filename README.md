# Sigismund 

## History 
He is the first High Marshal of the Black Templars and was the 2nd Lt of Regal Dorn, Father of the Iron Fists. Need I explain more about why I chose him as my AI?

## Vision 
The AI is here to manage my tasks for me and to reduce a lot of steps in between that cause friction. I'll use it akin to what Jarvis was for Tony, and eventually, Sigismund is going to be better. 
I plan on allowing this AI access to all my personal stuff as well so that it can manage my devices for me as well as my tasks.

## In Progress
- Trello - refinement of voice analysis and general refinement

## Things completed so far
- can access data from Trello Boards. - 28/10/2026
- is now capable of modifying it's own state files. - 14/12/2026
- is now capable of creating and moving cards between lists on the Command Deck board - 14/12/2026
- is capable of reading the cards in a list - 14/12/2026
- can read details about one single card - 14/12/2026
- can update details of one card - 15/12/2026
- task_manager layer works and sees how to create tasks as cards - 15/12/2026
- conversation layer started, can take basic task and description as input from user and convert data to final card and add it - 15/12/2026
- conversation layer finished, can now do CRUD cycle on the tasks taken as user input from CLI - 17/12/2026
- LLM layer started, bypasses conversation layer to directly use TaskDraft as the template for sending data directly to task_manager.py - 17/12/2026
- First working model of LLM works, still needs a lot of refining on intent detection, but it's a base model that works and is good enough for now - 19/12/2026
- LLM now has complete CRUD cycle, capable of detecting intent, still needs a lot of refinement, but it works for now - 19/12/2026
- added voice analysis using faster-whisper, Sigismund is now capable of analyzing voice input - 19/12/2026
