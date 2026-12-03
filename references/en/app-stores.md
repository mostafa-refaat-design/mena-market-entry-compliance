# App store review (Apple and Google)

*2026-12-03 - 11 rules - Apple App Review, Google Play*

## ALL-01 - Apple: local law is your responsibility
`Blocker` - Store listing and review

App Review states that apps must comply with all legal requirements in every location where they are made available. A listing in Saudi Arabia, the UAE or Egypt therefore carries the local rules in this pack, whether or not Apple checks them.

**Source:** Apple App Store Review Guidelines, 5.0 Legal - <https://developer.apple.com/app-store/review/guidelines/>

> Apps must comply with all legal requirements in any location where you make them available (if you're not sure, check with a lawyer).

## ALL-02 - Apple: consent, purpose strings and withdrawal
`Blocker` - Store listing and review

Apps that collect user or usage data must secure consent, must not make paid functionality depend on granting data access, and must give an easily accessible way to withdraw consent. Purpose strings must describe the use of the data clearly.

**Source:** Apple App Store Review Guidelines, 5.1.1(ii) Permission - <https://developer.apple.com/app-store/review/guidelines/>

> Apps that collect user or usage data must secure user consent for the collection, even if such data is considered to be anonymous at the time of or immediately following collection. Paid functionality must not be dependent on or require a user to grant access to this data. Apps must also provide the customer with an easily accessible and understandable way to withdraw consent.

## ALL-03 - Apple: user-generated content needs moderation tools
`Blocker` - Store listing and review

Apps that let users create, upload or share content, including AI content creation apps, must include a method for filtering objectionable material, a mechanism to report offensive content with timely responses, the ability to block abusive users, and published contact information.

**Source:** Apple App Store Review Guidelines, 1.2 User-Generated Content - <https://developer.apple.com/app-store/review/guidelines/>

> A method for filtering objectionable material from being posted to the app / A mechanism to report offensive content and timely responses to concerns / The ability to block abusive users from the service / Published contact information so users can easily reach you

## ALL-04 - Apple: metadata must be accurate and restrained
`Risk` - Store listing and review

App names are limited to 30 characters, screenshots must show the app in use, and metadata must not carry prices, promotional terms, other apps' names or trademarked terms to game search. Metadata must be suitable for all audiences.

**Source:** Apple App Store Review Guidelines, 2.3 Accurate Metadata - <https://developer.apple.com/app-store/review/guidelines/>

> App names must be limited to 30 characters. Metadata such as app names, subtitles, screenshots, and previews should not include prices, terms, or descriptions that are not specific to the metadata type.

## ALL-05 - Apple: age rating and local content ratings
`Risk` - Store listing and review

Answer the age-rating questions honestly. Where an app carries media that needs content ratings or warnings, the developer is responsible for meeting the local requirements of each territory where the app is available.

**Source:** Apple App Store Review Guidelines, 2.3.6 - <https://developer.apple.com/app-store/review/guidelines/>

> If your app includes media that requires the display of content ratings or warnings (such as films, music, games, etc.), you are responsible for complying with local requirements in each territory where your app is available.

## ALL-06 - Apple: digital features go through in-app purchase
`Risk` - Store listing and review

Unlocking features or functionality inside the app (subscriptions, credits, levels, premium content) must use in-app purchase; apps may not use their own unlock mechanisms such as license keys or QR codes.

**Source:** Apple App Store Review Guidelines, 3.1.1 In-App Purchase - <https://developer.apple.com/app-store/review/guidelines/>

> If you want to unlock features or functionality within your app ... you must use in-app purchase. Apps may not use their own mechanisms to unlock content or functionality, such as license keys, augmented reality markers, QR codes, cryptocurrencies and cryptocurrency wallets, etc.

## ALL-07 - Apple: account deletion and no forced login
`Risk` - Store listing and review

If the app supports account creation it must also offer account deletion inside the app. Apps may not require personal information to function except where it is directly relevant to core functionality or required by law.

**Source:** Apple App Store Review Guidelines, 5.1.1(v) Account Sign-In - <https://developer.apple.com/app-store/review/guidelines/>

> If your app supports account creation, you must also offer account deletion within the app.

## ALL-08 - Apple: Arabic metadata is supported, English is the default in these storefronts
`Risk` - Arabic and localization

Arabic is one of the languages App Store Connect accepts for metadata. Apple lists the default language for Saudi Arabia, the UAE and Egypt as English (U.K.), with Arabic as an additional supported language, so without an Arabic localization users in those markets see your English text.

**Source:** Apple App Store Connect - App Store localizations (supported languages and storefront default languages) - <https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/>

> SAU | Saudi Arabia | English (U.K.) | Arabic ... ARE | United Arab Emirates | English (U.K.) | Arabic ... EGY | Egypt | English (U.K.) | Arabic, French

## ALL-09 - Google Play: the Data safety form is mandatory
`Blocker` - Store listing and review

Every developer with an app on Google Play must complete the Data safety form, including apps that collect nothing, and must have a privacy policy. Declarations must cover data collected by third-party SDKs too, and a mismatch with app behaviour can lead to enforcement.

**Source:** Google Play Console Help - Provide information for Google Play's Data safety section - <https://support.google.com/googleplay/android-developer/answer/10787469>

> All developers that have an app published on Google Play must complete the Data safety form ... Even developers with apps that do not collect any user data must complete this form and provide a link to their privacy policy.

## ALL-10 - Google Play: metadata policy
`Risk` - Store listing and review

Titles, icons and descriptions must be honest, relevant and suitable for all audiences: no misleading claims, no emojis or repeated special characters in the title, no all-caps, no ranking or price claims, and a title of 30 characters or less.

**Source:** Google Play Developer Policy - Metadata - <https://support.google.com/googleplay/android-developer/answer/9898842>

> Your app title must be 30 characters or less. Don't use text or image in the app title, icon, or developer name that indicate store performance or ranking, price or promotional information

## ALL-11 - Google Play lists no extra country requirements for these three markets
`Advisory` - Store listing and review

Google's page on requirements for distributing apps in specific countries and regions lists Brazil, the EU and others, and carries no Saudi, UAE or Egypt section when this pack was checked. Play adds no extra gate for these markets; the regulator rules still apply through the local-law obligation.

**Source:** Google Play Console Help - Requirements for distributing apps in specific countries/regions - <https://support.google.com/googleplay/android-developer/answer/6223646>

> To distribute your apps in certain countries or regions, you may need to complete additional requirements to comply with regulatory authorities.

*Note:* Checked 2026-12-03: the page's country sections did not include SA, AE or EG.
