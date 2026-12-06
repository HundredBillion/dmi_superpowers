---
name: superpowers
description: Run one task under the full dmi-superpowers workflow. Only when the user types /superpowers followed by a task.
disable-model-invocation: true
---

# Superpowers on demand

Your human partner typed `/superpowers` to opt this task into the dmi-superpowers
workflow. The task is the text that follows the command:

$ARGUMENTS

If there is no task text, ask your human partner what they want to work on, then
continue below.

1. **Invoke `dmi-superpowers:using-superpowers` with the Skill tool now**, before
   any other response or action. Follow it for the rest of this session, including
   its rule that even a ~1% chance a skill applies means you invoke it.
2. **Start with the process skill the work calls for:** `brainstorming` for building
   or changing behavior, `systematic-debugging` for a bug or failing test. Follow the
   path that skill chooses. It scales the ceremony to the work, so take every step it
   requires. Do not skip a step because the request already looks detailed.
3. **Write a failing test before production code**, using `test-driven-development`,
   and use `verification-before-completion` before you claim the task is done.
4. **When a skill tells you to ask or wait for your human partner**, end your turn with
   the question and wait for the reply.
