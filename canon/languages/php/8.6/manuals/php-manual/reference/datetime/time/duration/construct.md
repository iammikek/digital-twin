<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::\_\_construct

Private constructor to disallow direct instantiation

# Description

<div data-wrapper="1" role="Time\\Duration">

private

</div>

<div data-wrapper="1" role="Time\\Duration">

Time\Duration::\_\_construct

</div>

This private constructor prevents `Time\Duration` objects from being created with `new`. Use one of the factory methods instead, which make the unit of the given value explicit: Time\Duration::fromSeconds, Time\Duration::fromNanoseconds, Time\Duration::fromMicroseconds, Time\Duration::fromMilliseconds, Time\Duration::fromMinutes, Time\Duration::fromHours, or Time\Duration::fromIso8601DurationString.

# Parameters

# Errors/Exceptions

Attempting to instantiate the class with `new` throws an Error.

# See Also

Time\Duration::fromSeconds

Time\Duration::fromIso8601DurationString
