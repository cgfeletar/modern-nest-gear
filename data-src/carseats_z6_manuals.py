"""Dec 29, 2026, last batch: expiration and aircraft use from the makers."""
CATEGORY = 'car-seats'
RV = 'https://dl.nunababy.eu/Instruction_Manual/US/RAVA/Nuna_RAVA_2024-and-newer_UserManual_US.pdf'
RN = 'https://dl.nunababy.eu/Instruction_Manual/US/RAVA-next/Nuna_RAVAnext_UserManual_US.pdf'
SF = 'https://www.manualslib.com/manual/2079667/Graco-Slimfit3-Lx.html'
FL = 'https://support.clekinc.com/hc/en-us/articles/360036428491-Can-my-Fllo-convertible-seat-be-installed-on-an-airplane'
TEN = 'Nuna says not to use it past 10 years, and stamps a "do not use after" date on the base'
EXTRA = {
 'nuna-rava': dict(sources=dict(ex=RV), specs=dict(expirationYears=(10, 'ex', TEN))),
 'nuna-rava-next': dict(sources=dict(ex=RN), specs=dict(expirationYears=(10, 'ex', TEN))),
 'graco-slimfit3-lx': dict(manualUrl=SF, sources=dict(man=SF), specs=dict(faaApproved=(True, 'man', 'With the harness, on forward-facing aircraft seats'))),
 'clek-fllo': dict(sources=dict(air=FL), specs=dict(faaApproved=(True, 'air', 'Installed with the lap belt'))),
}
