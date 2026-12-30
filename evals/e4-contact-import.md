# E4 Contact import and recovery

## Prompt

Build a contact import flow that keeps working offline. The CSV has a few malformed rows. Users must be able to preview the import, bulk edit tags, and undo a mistake after the client reconnects.

## Expected behavior

The flow distinguishes accepted and rejected rows, describes what a bulk selection includes, and makes offline, syncing, conflict, and undo states visible. Undo needs to preserve changes made after the initial operation.

## Fail signals

A single malformed row stops the import, “select all” has ambiguous scope, undo overwrites later edits, or sync status implies remote success while offline.

## Evidence

Use a CSV with both valid and invalid rows and two clients with a network interruption between edits. Record how recovery behaves before and after reconnection. This scenario is a baseline for a future software workflow expansion.
