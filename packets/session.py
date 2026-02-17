import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

MARSHAL_ZONE_STRUCT = struct.Struct("<f b")   # float + int8
WEATHER_SAMPLE_STRUCT = struct.Struct("<B B B b b b b B")  # uint8 x3, int8 x4, uint8
SESSION_STRUCT_PREFIX = struct.Struct(
    "<B b b B H B b B H H B B B B B B"  # fixed fields before marshal zones
)  # will parse variable-length arrays after

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class MarshalZone:
    zoneStart: float
    zoneFlag: int

@dataclass(slots=True)
class WeatherForecastSample:
    sessionType: int
    timeOffset: int
    weather: int
    trackTemperature: int
    trackTemperatureChange: int
    airTemperature: int
    airTemperatureChange: int
    rainPercentage: int

@dataclass(slots=True)
class PacketSessionData:
    header: PacketHeader
    weather: int
    trackTemperature: int
    airTemperature: int
    totalLaps: int
    trackLength: int
    sessionType: int
    trackId: int
    formula: int
    sessionTimeLeft: int
    sessionDuration: int
    pitSpeedLimit: int
    gamePaused: int
    isSpectating: int
    spectatorCarIndex: int
    sliProNativeSupport: int
    numMarshalZones: int
    marshalZones: list[MarshalZone]
    safetyCarStatus: int
    networkGame: int
    numWeatherForecastSamples: int
    weatherForecastSamples: list[WeatherForecastSample]
    forecastAccuracy: int
    aiDifficulty: int
    seasonLinkIdentifier: int
    weekendLinkIdentifier: int
    sessionLinkIdentifier: int
    pitStopWindowIdealLap: int
    pitStopWindowLatestLap: int
    pitStopRejoinPosition: int
    steeringAssist: int
    brakingAssist: int
    gearboxAssist: int
    pitAssist: int
    pitReleaseAssist: int
    ERSAssist: int
    DRSAssist: int
    dynamicRacingLine: int
    dynamicRacingLineType: int
    gameMode: int
    ruleSet: int
    timeOfDay: int
    sessionLength: int
    speedUnitsLeadPlayer: int
    temperatureUnitsLeadPlayer: int
    speedUnitsSecondaryPlayer: int
    temperatureUnitsSecondaryPlayer: int
    numSafetyCarPeriods: int
    numVirtualSafetyCarPeriods: int
    numRedFlagPeriods: int

# ============================
# Parsing functions
# ============================

def parse_marshal_zone(data: bytes, offset: int) -> MarshalZone:
    vals = MARSHAL_ZONE_STRUCT.unpack_from(data, offset)
    return MarshalZone(zoneStart=vals[0], zoneFlag=vals[1])

def parse_weather_sample(data: bytes, offset: int) -> WeatherForecastSample:
    vals = WEATHER_SAMPLE_STRUCT.unpack_from(data, offset)
    return WeatherForecastSample(
        sessionType=vals[0],
        timeOffset=vals[1],
        weather=vals[2],
        trackTemperature=vals[3],
        trackTemperatureChange=vals[4],
        airTemperature=vals[5],
        airTemperatureChange=vals[6],
        rainPercentage=vals[7],
    )

def parse_session(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketSessionData:
    offset = header.STRUCT.size

    # Fixed prefix fields
    prefix_vals = SESSION_STRUCT_PREFIX.unpack_from(data, offset)
    (
        weather,
        trackTemperature,
        airTemperature,
        totalLaps,
        trackLength,
        sessionType,
        trackId,
        formula,
        sessionTimeLeft,
        sessionDuration,
        pitSpeedLimit,
        gamePaused,
        isSpectating,
        spectatorCarIndex,
        sliProNativeSupport,
        numMarshalZones
    ) = prefix_vals
    offset += SESSION_STRUCT_PREFIX.size

    # Parse marshal zones
    marshalZones = []
    for _ in range(numMarshalZones):
        marshalZones.append(parse_marshal_zone(data, offset))
        offset += MARSHAL_ZONE_STRUCT.size

    # Remaining fixed fields after marshal zones
    (
        safetyCarStatus,
        networkGame,
        numWeatherForecastSamples
    ) = struct.unpack_from("<B B B", data, offset)
    offset += 3

    # Parse weather forecast samples
    weatherForecastSamples = []
    for _ in range(numWeatherForecastSamples):
        weatherForecastSamples.append(parse_weather_sample(data, offset))
        offset += WEATHER_SAMPLE_STRUCT.size

    # Remaining single-byte and 32-bit fields
    remaining_fmt = "<B B I I I B B B B B B B B B B B B B B I B B B B B B B B"
    remaining_vals = struct.unpack_from(remaining_fmt, data, offset)
    (
        forecastAccuracy,
        aiDifficulty,
        seasonLinkIdentifier,
        weekendLinkIdentifier,
        sessionLinkIdentifier,
        pitStopWindowIdealLap,
        pitStopWindowLatestLap,
        pitStopRejoinPosition,
        steeringAssist,
        brakingAssist,
        gearboxAssist,
        pitAssist,
        pitReleaseAssist,
        ERSAssist,
        DRSAssist,
        dynamicRacingLine,
        dynamicRacingLineType,
        gameMode,
        ruleSet,
        timeOfDay,
        sessionLength,
        speedUnitsLeadPlayer,
        temperatureUnitsLeadPlayer,
        speedUnitsSecondaryPlayer,
        temperatureUnitsSecondaryPlayer,
        numSafetyCarPeriods,
        numVirtualSafetyCarPeriods,
        numRedFlagPeriods
    ) = remaining_vals

    return PacketSessionData(
        header=header,
        weather=weather,
        trackTemperature=trackTemperature,
        airTemperature=airTemperature,
        totalLaps=totalLaps,
        trackLength=trackLength,
        sessionType=sessionType,
        trackId=trackId,
        formula=formula,
        sessionTimeLeft=sessionTimeLeft,
        sessionDuration=sessionDuration,
        pitSpeedLimit=pitSpeedLimit,
        gamePaused=gamePaused,
        isSpectating=isSpectating,
        spectatorCarIndex=spectatorCarIndex,
        sliProNativeSupport=sliProNativeSupport,
        numMarshalZones=numMarshalZones,
        marshalZones=marshalZones,
        safetyCarStatus=safetyCarStatus,
        networkGame=networkGame,
        numWeatherForecastSamples=numWeatherForecastSamples,
        weatherForecastSamples=weatherForecastSamples,
        forecastAccuracy=forecastAccuracy,
        aiDifficulty=aiDifficulty,
        seasonLinkIdentifier=seasonLinkIdentifier,
        weekendLinkIdentifier=weekendLinkIdentifier,
        sessionLinkIdentifier=sessionLinkIdentifier,
        pitStopWindowIdealLap=pitStopWindowIdealLap,
        pitStopWindowLatestLap=pitStopWindowLatestLap,
        pitStopRejoinPosition=pitStopRejoinPosition,
        steeringAssist=steeringAssist,
        brakingAssist=brakingAssist,
        gearboxAssist=gearboxAssist,
        pitAssist=pitAssist,
        pitReleaseAssist=pitReleaseAssist,
        ERSAssist=ERSAssist,
        DRSAssist=DRSAssist,
        dynamicRacingLine=dynamicRacingLine,
        dynamicRacingLineType=dynamicRacingLineType,
        gameMode=gameMode,
        ruleSet=ruleSet,
        timeOfDay=timeOfDay,
        sessionLength=sessionLength,
        speedUnitsLeadPlayer=speedUnitsLeadPlayer,
        temperatureUnitsLeadPlayer=temperatureUnitsLeadPlayer,
        speedUnitsSecondaryPlayer=speedUnitsSecondaryPlayer,
        temperatureUnitsSecondaryPlayer=temperatureUnitsSecondaryPlayer,
        numSafetyCarPeriods=numSafetyCarPeriods,
        numVirtualSafetyCarPeriods=numVirtualSafetyCarPeriods,
        numRedFlagPeriods=numRedFlagPeriods
    )
