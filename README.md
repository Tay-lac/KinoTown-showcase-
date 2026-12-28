# KinoTown

A Windows app that turns an idea into a finished animated short video. It handles the script, animation, voice, sound and quality checks, and nothing is posted without the owner's approval.

**Website:** [kinotown.com](https://kinotown.com) · **Status:** in development, not on sale yet

[![Watch the 60-second KinoTown demo](images/demo-preview.jpg)](video/KinoTown_demo.mp4)

**[Watch the 60-second demo](video/KinoTown_demo.mp4)**

![The KinoTown dashboard, an animated town where every channel is a house](images/shot-town.png)

*Channels and numbers in the screenshots are samples.*

## The problem

Making a short animated video takes many separate steps and tools, and AI-generated video often has small visual mistakes: hands that don't touch what they hold, objects that flicker, text that gets cut off. KinoTown puts the steps into one pipeline and checks the result before a person sees it.

## How it works

```mermaid
flowchart TD
    A[Idea] --> B[Script written by Claude]
    B --> C[Script checks]
    C --> D[Animation, voice and sound]
    D --> E[AI review of every shot]
    E -- problems found --> D
    E -- passes --> F[Technical checks]
    F --> G[Owner approves]
    G --> H[Post to YouTube or TikTok]
```

## The AI review step

The model that reviews a video is not the one that made it. It goes through pictures of every shot, zooms in on anything suspicious, and rates each problem by how likely a viewer is to notice it. Serious problems send the video back for fixes.

In one test, this step found 10 mistakes in a video that another AI model had already approved.

![The review page, where the owner watches and approves a video](images/shot-review.png)

## Results so far

- 29 finished videos, as of December 24, 2026
- Median AI cost of about $12 per video

## Built with

Python, FastAPI, JavaScript, Claude, Blender, Remotion, Three.js, YouTube and TikTok APIs

## Code sample

The full source is private because KinoTown is planned as a paid product. [`sample/review_merge.py`](sample/review_merge.py) is a simplified version of the logic that cleans up and merges the AI reviewers' answers and decides whether a video needs another round.

```
python -m unittest discover tests
```

## About

Built by Taymari La Cour, a Computer Science student at New Mexico State University with a concentration in Artificial Intelligence. I develop KinoTown with Claude Code as an AI coding assistant. I'm happy to walk through the full code in an interview.

[LinkedIn](https://linkedin.com/in/taymari-la-cour-nm)

© 2026 Taymari La Cour. All rights reserved.
