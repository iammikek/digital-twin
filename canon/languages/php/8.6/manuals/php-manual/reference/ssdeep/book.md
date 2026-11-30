<!-- Source: PHP Documentation, php/doc-en, reference/ssdeep/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

ssdeep is a utility for creating and comparing fuzzy hashes or [context-triggered piecewise hashing](https://dfrws.org/2006/proceedings/12-Kornblum.pdf).

Fuzzy hashing can match signatures which have "...sequences of identical bytes in the same order, although bytes in between these sequences may be different in both content and length" ([ ssdeep project page](https://ssdeep.sourceforge.net)).

This extension provides functions for creating and comparing fuzzy hashes.
