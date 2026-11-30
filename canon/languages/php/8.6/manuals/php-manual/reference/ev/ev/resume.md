<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/resume.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::resume

Resume previously suspended default event loop

# Description

    void Ev::resume()

Ev::suspend and Ev::resume methods suspend and resume a loop correspondingly.

All timer watchers will be delayed by the time spent between *suspend* and *resume*, and all *periodic* watchers will be rescheduled(that is, they will lose any events that would have occurred while suspended).

After calling Ev::suspend it is not allowed to call any function on the given loop other than Ev::resume. Also it is not allowed to call Ev::resume without a previous call to Ev::suspend.

Calling *suspend* / *resume* has the side effect of updating the event loop time(see Ev::nowUpdate ).

# Parameters

# Return Values

# See Also

Ev::suspend
