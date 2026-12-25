import unittest.mock as mock
import pytest
import os

from datetime import datetime
from time import sleep

from ogn.parser.parse import parse
from ogn.parser.exceptions import AprsParseError


def _parse_valid_beacon_data_file(filename, beacon_type):
    with open(os.path.dirname(__file__) + '/../../../ogn-aprs-protocol/valid_messages/' + filename) as f:
        for line in f:
            if line.strip() == '':
                continue

            message = parse(line, datetime(2015, 4, 10, 17, 0))
            assert message is not None
            if message['aprs_type'] == 'position' or message['aprs_type'] == 'status':
                assert message['beacon_type'] == beacon_type


def test_flyxc_beacons():
    _parse_valid_beacon_data_file(filename='FXCAPP_flyxc.txt', beacon_type='unknown')


def test_adsb_beacons():
    _parse_valid_beacon_data_file(filename='OGADSB_ADSB.txt', beacon_type='unknown')


def test_adsl_beacons():
    _parse_valid_beacon_data_file(filename='OGADSL_Tracker_with_ADSL.txt', beacon_type='unknown')


def test_airmate_beacons():
    _parse_valid_beacon_data_file(filename='OGAIRM_Airmate.txt', beacon_type='unknown')


def test_apik_beacons():
    _parse_valid_beacon_data_file(filename='OGAPIK_APIKdevice.txt', beacon_type='unknown')


def test_capturs_beacons():
    _parse_valid_beacon_data_file(filename='OGCAPT_Capturs.txt', beacon_type='capturs')


def test_evario_beacons():
    _parse_valid_beacon_data_file(filename='OGEVARIO_evario.txt', beacon_type='unknown')


def test_flarm_beacons():
    _parse_valid_beacon_data_file(filename='OGFLR_Flarm.txt', beacon_type='flarm')


def test_flymaster_beacons():
    _parse_valid_beacon_data_file(filename='OGFLYM_Flymaster.txt', beacon_type='flymaster')


def test_inreach_beacons():
    _parse_valid_beacon_data_file(filename='OGNINRE_InReach.txt', beacon_type='inreach')


def test_lt24_beacons():
    _parse_valid_beacon_data_file(filename='OGLT24_LiveTrack24.txt', beacon_type='lt24')


def test_naviter_beacons():
    _parse_valid_beacon_data_file(filename='OGNAVI_Naviter.txt', beacon_type='naviter')


def test_delay_beacons():
    _parse_valid_beacon_data_file(filename='OGNDELAY_Delay.txt', beacon_type='tracker')


def test_wx_beacons():
    _parse_valid_beacon_data_file(filename='OGNDVS_wx.txt', beacon_type='unknown')


def test_nemo_beacons():
    _parse_valid_beacon_data_file(filename='OGNEMO_Nemo.txt', beacon_type='unknown')


def test_flying_neurons_beacons():
    _parse_valid_beacon_data_file(filename='OGNFNO_FlyingNeurons.txt', beacon_type='unknown')


def test_fanet_weather_beacons():
    _parse_valid_beacon_data_file(filename='OGNFNT_Fanet_weather.txt', beacon_type='fanet')


def test_fanet_beacons():
    _parse_valid_beacon_data_file(filename='OGNFNT_Fanet.txt', beacon_type='fanet')


def test_microtrack_beacons():
    _parse_valid_beacon_data_file(filename='OGNMTK_Microtrack.txt', beacon_type='microtrak')


def test_myc_tracker_beacons():
    _parse_valid_beacon_data_file(filename='OGNMYC_OGNtracker.txt', beacon_type='unknown')


def test_receiver_beacons():
    _parse_valid_beacon_data_file(filename='OGNSDR_TCPIPmsgs.txt', beacon_type='receiver')


def test_safesky_beacons():
    _parse_valid_beacon_data_file(filename='OGNSKY_SafeSky.txt', beacon_type='safesky')


def test_ognbase_beacons():
    _parse_valid_beacon_data_file(filename='OGNSXR_OGNbase.txt', beacon_type='unknown')


def test_tracker_beacons():
    _parse_valid_beacon_data_file(filename='OGNTRK_OGNtracker.txt', beacon_type='tracker')


def test_thethingsnetwork_beacons():
    _parse_valid_beacon_data_file(filename='OGNTTN_TheThingsNetwork.txt', beacon_type='unknown')


def test_wingman_beacons():
    _parse_valid_beacon_data_file(filename='OGNWMN_Wingman.txt', beacon_type='unknown')


def test_pilot_aware_beacons():
    _parse_valid_beacon_data_file(filename='OGPAW_PilotAware.txt', beacon_type='pilot_aware')


def test_skylines_beacons():
    _parse_valid_beacon_data_file(filename='OGSKYL_Skylines.txt', beacon_type='skylines')


def test_spider_beacons():
    _parse_valid_beacon_data_file(filename='OGSPID_Spider.txt', beacon_type='spider')


def test_spot_beacons():
    _parse_valid_beacon_data_file(filename='OGSPOT_Spot.txt', beacon_type='spot')


def test_sitaco_beacons():
    message = parse("SITB4E21C>OGNSIT,qOR:/104212h4842.74N/00918.94E'072/024/A=001354 !W16! id37B4E21C +039fpm",
                    reference_timestamp=datetime(2015, 4, 10, 17, 0), use_server_timestamp=False)

    assert message['aprs_type'] == 'position'
    assert message['beacon_type'] == 'sitaco'
    assert message['dstcall'] == 'OGNSIT'
    assert message['name'] == 'SITB4E21C'
    assert message['address'] == 'B4E21C'
    assert message['address_type'] == 3
    assert message['aircraft_type'] == 13
    assert message['track'] == 72


def test_ecp_tracker_beacons():
    message = parse(
        "ECPF14A2B>OGNECP,qOR:/121504h4204.87N/00148.99Eg185/018/A=004659 !W20! id1FF14A2B +354fpm +2.5rot gps4x6",
        reference_timestamp=datetime(2026, 12, 22, 12, 15),
        use_server_timestamp=False,
    )

    assert message['aprs_type'] == 'position'
    assert message['beacon_type'] == 'ecp_tracker'
    assert message['dstcall'] == 'OGNECP'
    assert message['name'] == 'ECPF14A2B'
    assert message['address'] == 'F14A2B'
    assert message['address_type'] == 3
    assert message['aircraft_type'] == 7
    assert message['track'] == 185
    assert message['climb_rate'] == pytest.approx(1.79832, abs=1e-3)
    assert message['turn_rate'] == pytest.approx(7.5)

    flarm_msg = parse(
        "FLRDD5A01>OGNECP,qOR:/121830h4206.40N/00150.12Eg270/020/A=005120 !W12! id1EDD5A01 +197fpm -1.5rot gps4x5",
        reference_timestamp=datetime(2026, 12, 22, 12, 18),
        use_server_timestamp=False,
    )

    assert flarm_msg['beacon_type'] == 'ecp_tracker'
    assert flarm_msg['name'] == 'FLRDD5A01'
    assert flarm_msg['address'] == 'DD5A01'
    assert flarm_msg['address_type'] == 2
    assert flarm_msg['aircraft_type'] == 7

    random_msg = parse(
        "ECPF27B9C>OGNECP,qOR:/121610h4208.15N/00151.40Eg045/015/A=005912 !W35! id1CF27B9C +492fpm -3.0rot gps3x5",
        reference_timestamp=datetime(2026, 12, 22, 12, 16),
        use_server_timestamp=False,
    )

    assert random_msg['beacon_type'] == 'ecp_tracker'
    assert random_msg['name'] == 'ECPF27B9C'
    assert random_msg['address'] == 'F27B9C'
    assert random_msg['address_type'] == 0
    assert random_msg['aircraft_type'] == 7


def test_generic_beacons():
    message = parse("EPZR>WTFDSTCALL,TCPIP*,qAC,GLIDERN1:>093456h this is a comment")

    assert message['aprs_type'] == 'status'
    assert message['beacon_type'] == 'unknown'

    assert message['user_comment'] == "this is a comment"


def test_fail_parse_none():
    with pytest.raises(TypeError):
        parse(None)


def test_fail_empty():
    with pytest.raises(AprsParseError):
        parse("")


def test_fail_validationassert():
    with pytest.raises(AprsParseError):
        parse("notAValidString")


def test_fail_bad_string():
    with pytest.raises(AprsParseError):
        parse("Lachens>APRS,TCPIwontbeavalidstring")


def test_v026_chile():
    # receiver beacons from chile have a APRS position message with a pure user comment
    message = parse("VITACURA1>APRS,TCPIP*,qAC,GLIDERN4:/201146h3322.79SI07034.80W&/A=002329 Vitacura Municipal Aerodrome, Club de Planeadores Vitacura")
    assert message['user_comment'] == "Vitacura Municipal Aerodrome, Club de Planeadores Vitacura"

    message_with_id = parse("ALFALFAL>APRS,TCPIP*,qAC,GLIDERN4:/221830h3330.40SI07007.88W&/A=008659 Alfalfal Hidroelectric Plant, Club de Planeadores Vitacurs")
    assert message_with_id['user_comment'] == "Alfalfal Hidroelectric Plant, Club de Planeadores Vitacurs"


@pytest.mark.skip(reason="FIXME: standalone it works, but on the CI it fails")
@mock.patch('ogn.parser.parse_module.createTimestamp')
def test_default_reference_date(createTimestamp_mock):
    valid_aprs_string = "Lachens>APRS,TCPIP*,qAC,GLIDERN2:/165334h4344.70NI00639.19E&/A=005435 v0.2.1 CPU:0.3 RAM:1764.4/2121.4MB NTP:2.8ms/+4.9ppm +47.0C RF:+0.70dB"

    parse(valid_aprs_string)
    call_args_before = createTimestamp_mock.call_args

    sleep(1)

    parse(valid_aprs_string)
    call_args_seconds_later = createTimestamp_mock.call_args

    assert call_args_before != call_args_seconds_later


def test_no_receiver():
    result = parse("EDFW>OGNSDR:/102713h4949.02NI00953.88E&/A=000984")

    assert result['aprs_type'] == 'position'
    assert result['beacon_type'] == 'receiver'

    assert result['name'] == 'EDFW'
    assert result['dstcall'] == 'OGNSDR'
    assert result.get('receiver_name') is None


def test_uphere_beacons():
    _parse_valid_beacon_data_file(filename='OGNUPH_Uphere.txt', beacon_type='uphere')
