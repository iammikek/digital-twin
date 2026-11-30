<!-- Source: PHP Documentation, php/doc-en, reference/hrtime/book.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

The HRTime extension implements a high resolution StopWatch class. It uses the best possible APIs on different platforms which brings resolution up to nanoseconds. It also makes possible to implement a custom stopwatch using low level ticks delivered by the underlying APIs.

> [!NOTE]
> As of PHP 7.3.0 the related function `hrtime` is part of the core.
