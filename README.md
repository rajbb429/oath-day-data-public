# Oath Day data

`officials.json` lists current U.S. office holders (President, Vice President, Speaker, Chief Justice, senators, representatives and governors) for the Oath Day study app. The app downloads it once a day.

It is refreshed daily from the [danpune/greencard-checklist](https://github.com/danpune/greencard-checklist) feed, which is compiled from senate.gov, clerk.house.gov, nga.org and uscis.gov. `sync.py` rejects incomplete data. This is not a government source.
